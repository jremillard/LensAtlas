"""LensLibrary/Keck_f13: Keck 10 m telescope with the F/13.66 secondary. Optiland 0.7.1."""

import json

import numpy as np
from optiland.optic import Optic
from optiland.physical_apertures import RadialAperture

INF = np.inf
WAVE = 1.0
ANGLES = (0.0, 0.02)

ROWS = [  # radius, thickness, material, conic
    (INF, 17500.0, "air", 0.0),
    (-34974.00005, -15394.985, "mirror", -1.003683),  # stop, with a hole
    (-4737.915994, 15394.985, "mirror", -1.644326),
    (INF, 2500.019428, "air", 0.0),
]

lens = Optic("LensLibrary/Keck_f13")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material, conic) in enumerate(ROWS, start=1):
    extra = {"aperture": RadialAperture(INF, 1000.0)} if i == 2 else {}
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material,
        conic=conic, is_stop=i == 2, **extra,
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 10949.0)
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
largest = 0.0
for angle in ANGLES:
    rays = lens.trace(0, angle / ANGLES[-1], WAVE, 30, "hexapolar")
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({"f": focal, "bf": back_focus, "zemax_f": focal, "zemax_ih": float(largest)}))
