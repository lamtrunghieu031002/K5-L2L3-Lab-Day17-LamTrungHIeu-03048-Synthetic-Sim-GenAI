import json, os, sys, time
import torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler, LCMScheduler

OUT = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 8
ONLY = sys.argv[3] if len(sys.argv) > 3 else None  # e.g. "g1_01" for a test
LCM = os.environ.get("LCM") == "1"  # LCM-LoRA: 6 steps instead of 20
STEPS = 6 if LCM else 20
GUIDANCE = 1.5 if LCM else 7.5
MODEL = "stable-diffusion-v1-5/stable-diffusion-v1-5"
torch.set_num_threads(os.cpu_count())

pipe = StableDiffusionPipeline.from_pretrained(MODEL, variant="fp16", torch_dtype=torch.float32, safety_checker=None)
if LCM:
    pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)
    pipe.load_lora_weights("latent-consistency/lcm-lora-sdv1-5", weight_name="pytorch_lora_weights.safetensors")
    pipe.fuse_lora()
else:
    pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)
pipe.set_progress_bar_config(disable=True)

STYLE = ", realistic dashcam photo, forward-facing camera mounted on car hood, eye level, wide angle, photorealistic, sharp focus, 4k"
NEG = ("cartoon, illustration, painting, 3d render, anime, deformed, distorted body, extra limbs, missing legs, "
       "warped wheels, melted car, duplicate, blurry, lowres, watermark, text, logo, aerial view, top-down view")
PROMPTS = {
  "g1": ["child stepping out from behind a parked yellow city bus on a Vietnamese residential street, motorbikes parked on sidewalk, daytime",
         "small schoolboy running into the road from behind a stopped bus in Vietnam, narrow street with shophouses, afternoon"],
  "g2": ["Hanoi street at night, heavy rain, pedestrian with umbrella crossing the road in front of the car, wet road reflections, street lights",
         "rainy night in Ho Chi Minh City, person in raincoat crossing street at crosswalk, cars and a bus ahead, glowing reflections on wet asphalt"],
  "g3": ["narrow Vietnamese alley, parked cars along the wall, several people walking, daytime, tube houses, electric wires overhead",
         "busy small street in Hanoi old quarter, parked car and van, pedestrians and street vendors, bright daylight"],
  "g4": ["Vietnamese highway in dense fog, a bus and cars ahead with tail lights, person walking on the roadside, early morning",
         "Vietnamese city road at sunset, strong backlight sun glare, silhouettes of pedestrians crossing, cars and a bus ahead"],
  "g5": ["crowded Vietnamese city street at rush hour, city buses, cars, many pedestrians and motorbike riders, evening",
         "traffic jam in Ho Chi Minh City at rush hour, bus in front, cars on both sides, people crossing between vehicles"],
}
# Vòng 2 (ảnh thứ 7 trở đi): vòng 1 của G3/G4 ra nhiều đường trống, nên đặt vật ở gần camera.
EXTRA = {
  "g3": ["pedestrians walking right in front of the car in a narrow Vietnamese street, parked cars on both sides close to camera, daytime",
         "close view of people crossing a small Hanoi street between a parked white car and a van, shophouses, daylight"],
  "g4": ["Vietnamese city street in dense fog, a city bus close ahead with tail lights on, pedestrians crossing the road in the fog in front of the car",
         "Vietnamese city street at sunset with strong sun glare, pedestrians crossing the zebra crossing right in front of the car, a bus and cars waiting nearby"],
}
os.makedirs(OUT, exist_ok=True)
logp = os.path.join(OUT, "provenance.json")
log = json.load(open(logp)) if os.path.exists(logp) else []
done = {e["file"] for e in log}
for g, variants in PROMPTS.items():
    for i in range(N):
        name = f"{g}_{i+1:02d}.png"
        if (ONLY and not name.startswith(ONLY)) or name in done:
            continue
        pool = EXTRA[g] if i >= 6 and g in EXTRA else variants
        prompt = pool[i % len(pool)] + STYLE
        seed = 1700 + int(g[1]) * 100 + i
        t = time.time()
        img = pipe(prompt, negative_prompt=NEG, width=768, height=432, num_inference_steps=STEPS,
                   guidance_scale=GUIDANCE, generator=torch.Generator("cpu").manual_seed(seed)).images[0]
        img.save(os.path.join(OUT, name))
        log.append({"file": name, "group": g, "prompt": prompt, "negative": NEG, "seed": seed, "steps": STEPS,
                    "guidance": GUIDANCE, "size": [768, 432], "model": MODEL, "scheduler": "LCM + lcm-lora-sdv1-5" if LCM else "DPMSolverMultistep",
                    "device": "CPU float32"})
        json.dump(log, open(logp, "w"), indent=1, ensure_ascii=False)
        print(name, f"{time.time()-t:.0f}s", flush=True)
print("DONE", len(log), flush=True)
