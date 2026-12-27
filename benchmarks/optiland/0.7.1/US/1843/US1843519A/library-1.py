"""US1843519A/library-1: four-element projection lens, f/2.2. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVE = 0.55
FIELDS = (0, 5, 8)

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.65, 12, (1.511, 60.6)),  # stop
    (-73.65, 3.5, (1.62, 36.3)),
    (INF, 73.32, None),
    (67.4, 11, (1.511, 60.6)),
    (-38, 2.5, (1.62, 36.3)),
    (-155, 44.43682038, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US1843519A/library-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 1,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 2.2)
lens.fields.set_type("angle")
for angle in FIELDS:
    lens.fields.add(y=angle)
lens.wavelengths.add(WAVE, is_primary=True)
lens.ray_tracer.set_aiming("robust")


VIGNETTING = {0: (0.0, 0.0), 5: (0.0, 0.0), 8: (-0.167563, 0.16758)}  # field: (VDY, VCY)


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    out = 0.0
    for angle in FIELDS:
        shift, cut = VIGNETTING[angle]
        px, py = np.zeros(2), np.array([shift + 1 - cut, shift - 1 + cut])
        rays = lens.trace_generic(0, angle / FIELDS[-1], px, py, WAVE)
        out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


y, u = lens.paraxial.marginal_ray()
f = value(lens.paraxial.f2())
print(json.dumps({"f": f, "zemax_f": abs(f), "zemax_bf": -value(y[-2]) / value(u[-2]), "zemax_ih": largest()}))
