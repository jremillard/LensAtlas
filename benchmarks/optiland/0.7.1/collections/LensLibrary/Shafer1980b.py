"""LensLibrary/Shafer1980b: two-mirror X-ray telescope. Optiland 0.7.1."""

import json

import numpy as np
from optiland.optic import Optic
from optiland.physical_apertures import RadialAperture

INF = np.inf
WAVE = 0.55
ANGLES = (0.0, 0.35, 0.5)

ROWS = [  # radius, thickness, material, conic, radius of the hole
    (INF, 10.0, "air", 0.0, 0.0),
    (44.74250959, -5.0, "mirror", -0.004642947843, 40.0),  # stop
    (46.43269899, 152.6576496, "mirror", 0.01364625166, 44.0),
]

lens = Optic("LensLibrary/Shafer1980b")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material, conic, hole) in enumerate(ROWS, start=1):
    extra = {"aperture": RadialAperture(INF, hole)} if hole else {}
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material,
        conic=conic, is_stop=i == 2, **extra,
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 85.0)
lens.fields.set_type("angle")
for angle in ANGLES:
    lens.fields.add(y=angle)
lens.wavelengths.add(WAVE, is_primary=True)


def value(x):
    return float(np.ravel(x)[0])


y, u = lens.paraxial.marginal_ray()
px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for angle in ANGLES:
    # Only the annulus between the hole and the rim of the pupil gets through.
    rays = lens.trace_generic(0, angle / ANGLES[-1], px, py, WAVE)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({
    "zemax_f": abs(value(lens.paraxial.f2())),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": float(largest),
}))
