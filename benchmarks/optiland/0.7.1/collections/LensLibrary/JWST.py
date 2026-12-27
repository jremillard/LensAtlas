"""LensLibrary/JWST: three-mirror telescope model. Optiland 0.7.1."""

import json

import numpy as np
from optiland.optic import Optic
from optiland.physical_apertures import RadialAperture

INF = np.inf
WAVES = (0.6, 1.0, 10.0, 28.5)
ANGLES = (0.0, 0.04, 0.0566667)

ROWS = [  # radius, thickness, material, conic
    (INF, 7500.0, "air", 0.0),
    (-16000.0, -7187.9, "mirror", -0.995737),  # stop
    (-1895.7, 5672.4, "mirror", -1.716789),
    (INF, 2455.3, "air", 0.0),  # first image plane
    (-3320.9, -5120.191518, "mirror", -0.624719),
]

lens = Optic("LensLibrary/JWST")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material, conic) in enumerate(ROWS, start=1):
    extra = {"aperture": RadialAperture(INF, 407.0)} if i == 1 else {}
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material,
        conic=conic, is_stop=i == 2, **extra,
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 7000.0)
lens.fields.set_type("angle")
for angle in ANGLES:
    lens.fields.add(y=angle)
for w in WAVES:
    lens.wavelengths.add(w, is_primary=w == WAVES[0])


def value(x):
    return float(np.ravel(x)[0])


y, u = lens.paraxial.marginal_ray()
px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for angle in ANGLES:
    for w in WAVES:
        rays = lens.trace_generic(0, angle / ANGLES[-1], px, py, w)
        ok = np.ravel(rays.i) > 0
        largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({
    "zemax_f": abs(value(lens.paraxial.f2())),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": float(largest),
}))
