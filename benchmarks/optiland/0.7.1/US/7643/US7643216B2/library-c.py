"""US7643216B2/library-c: stereo microscope objective, 8 elements, f/1.45. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 5, 10)

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 10, None),
    (-276.92831, 7.65175, (1.62286, 60.08)),
    (-65.99372, 7, (1.51045, 60.98)),
    (-214.01477, 10.76007, None),
    (-49.2205, 7, (1.75844, 52.1)),  # stop
    (-82.85538, 0.15, None),
    (121.89972, 17.4, (1.53019, 67.58)),
    (-78.2061, 0.15, None),
    (160.14134, 18.7, (1.48794, 80.07)),
    (-56.32682, 7, (1.75844, 52.1)),
    (76.6279, 2.04381, None),
    (81.26925, 13.5, (1.53019, 67.58)),
    (-179.1018, 0.15, None),
    (87.89693, 11.1, (1.53019, 67.58)),
    (-330.28404, 61.02749212, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7643216B2/library-c")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 5,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 1.45)
lens.fields.set_type("angle")
for angle in FIELDS:
    lens.fields.add(y=angle)
for wave in WAVES:
    lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
lens.ray_tracer.set_aiming("robust")


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for angle in FIELDS:
        for wave in WAVES:
            rays = lens.trace_generic(0, angle / FIELDS[-1], px, py, wave)
            out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


y, u = lens.paraxial.marginal_ray()
f = value(lens.paraxial.f2())
bf = -value(y[-2]) / value(u[-2])
print(json.dumps({"f": f, "wd": bf, "zemax_f": abs(f), "zemax_bf": bf, "zemax_ih": largest()}))
