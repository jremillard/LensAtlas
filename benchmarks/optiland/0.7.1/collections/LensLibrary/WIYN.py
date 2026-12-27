"""LensLibrary/WIYN: WIYN 3.5 m Ritchey-Chretien telescope. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.optic import Optic
from optiland.physical_apertures import RadialAperture

INF = np.inf
WAVE = 0.55
ANGLES = (0.0, 0.14, 0.2)
EPD = 7000.0

ROWS = [  # radius, thickness, material, conic
    (INF, 4300.0, "air", 0.0),
    (-12253.5, -4202.869, "mirror", -1.0708),  # stop
    (-5332.0, 4202.869, "mirror", -3.74),
    (INF, 2708.511447, "air", 0.0),
]

lens = Optic("LensLibrary/WIYN")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material, conic) in enumerate(ROWS, start=1):
    extra = {"aperture": RadialAperture(INF, 650.0)} if i == 1 else {}
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material,
        conic=conic, is_stop=i == 2, **extra,
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
for angle in ANGLES:
    lens.fields.add(y=angle)
lens.wavelengths.add(WAVE, is_primary=True)


def value(x):
    return float(np.ravel(x)[0])


focal = abs(value(lens.paraxial.f2()))
y, u = lens.paraxial.marginal_ray()
# Distance from the secondary (last surface with power) to the paraxial focus.
# The plane surface 4 is in air, so it adds its distance unchanged.
back_focus = ROWS[2][1] - value(y[-2]) / value(u[-2])
chief = abs(value(lens.trace_generic(0, 1, 0, 0, WAVE).y))
largest = 0.0
for angle in ANGLES:
    rays = lens.trace(0, angle / ANGLES[-1], WAVE, 30, "hexapolar")
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({
    "f": focal,
    "fno": focal / EPD,
    "scale": math.degrees(1 / focal) * 3600,
    "bf": back_focus,
    "dist": 100 * (chief / (focal * math.tan(math.radians(ANGLES[-1]))) - 1),
    "zemax_f": focal,
    "zemax_ih": float(largest),
}))
