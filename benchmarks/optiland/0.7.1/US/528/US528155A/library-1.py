"""US528155A/library-1: Dagor-type symmetric camera lens, f/8. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 17.7, 26.6)

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.835, 7.334, (1.6131, 56.3)),
    (-54.324, 1.833, (1.568, 56)),
    (19.853, 4.584, (1.515, 54.7)),
    (49.088, 5.5, None),
    (INF, 5.5, None),  # stop
    (-49.088, 4.584, (1.515, 54.7)),
    (-19.853, 1.833, (1.568, 56)),
    (54.324, 7.334, (1.6131, 56.3)),
    (-45.835, 222.915804, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US528155A/library-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 5,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 8)
lens.fields.set_type("angle")
for angle in FIELDS:
    lens.fields.add(y=angle)
for wave in WAVES:
    lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
lens.ray_tracer.set_aiming("robust")


VIGNETTING = {0: (0.0, 0.0), 17.7: (0.0105037, 0.0774976), 26.6: (0.0354889, 0.230734)}  # field: (VDY, VCY)


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    out = 0.0
    for angle in FIELDS:
        shift, cut = VIGNETTING[angle]
        px, py = np.zeros(2), np.array([shift + 1 - cut, shift - 1 + cut])
        for wave in WAVES:
            rays = lens.trace_generic(0, angle / FIELDS[-1], px, py, wave)
            out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


y, u = lens.paraxial.marginal_ray()
f = value(lens.paraxial.f2())
print(json.dumps({"f": f, "zemax_f": abs(f), "zemax_bf": -value(y[-2]) / value(u[-2]), "zemax_ih": largest()}))
