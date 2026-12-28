"""LensLibrary/Shafer1980: two-mirror X-ray telescope. Optiland 0.7.1."""

import json

import numpy as np
from optiland.optic import Optic
from optiland.physical_apertures import RadialAperture

INF = np.inf
WAVE = 0.55
ANGLES = (0.0,)

ROWS = [  # radius, thickness, material, radius of the hole
    (INF, 10.0, "air", 0.0),
    (50.0, -5.0, "mirror", 40.0),  # stop
    (50.0, 174.8243911, "mirror", 44.0),
]

lens = Optic("LensLibrary/Shafer1980")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material, hole) in enumerate(ROWS, start=1):
    extra = {"aperture": RadialAperture(INF, hole)} if hole else {}
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material,
        is_stop=i == 2, **extra,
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
# Only the annulus between the hole and the rim of the pupil gets through.
rays = lens.trace_generic(0, 0, px, py, WAVE)
ok = np.ravel(rays.i) > 0
largest = np.nanmax(np.hypot(rays.x, rays.y)[ok])

print(
    json.dumps(
        {
            "zemax_f": abs(value(lens.paraxial.f2())),
            "zemax_bf": -value(y[-2]) / value(u[-2]),
            "zemax_ih": float(largest),
        }
    )
)
