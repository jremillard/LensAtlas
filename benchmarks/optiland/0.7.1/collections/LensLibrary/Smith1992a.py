"""LensLibrary/Smith1992a: Hypergon type wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import DataMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
ANGLES = (0.0, 33.5, 67.0)
# BK1 is not in the package: indices of lens.md
BK1 = DataMaterial.from_samples(WAVES, [1.5156636, 1.510091, 1.5076263], name="BK1")

ROWS = [  # radius, thickness, material
    (8.57, 2.2, BK1),
    (8.63, 6.9, "air"),
    (INF, 6.9, "air"),  # stop
    (-8.63, 2.2, BK1),
    (-8.57, 92.92476078, "air"),
]

lens = Optic("LensLibrary/Smith1992a")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material, is_stop=i == 3
    )
lens.surfaces.add(index=len(ROWS) + 1)


def value(x):
    return float(np.ravel(x)[0])


lens.wavelengths.add(WAVES[1], is_primary=True)
for w in (WAVES[0], WAVES[2]):
    lens.wavelengths.add(w)
lens.set_aperture("EPD", 1.0)
focal = abs(value(lens.paraxial.f2()))
lens.set_aperture("EPD", focal / 20)
lens.fields.set_type("angle")
for angle in ANGLES:
    lens.fields.add(y=angle)
lens.ray_tracer.set_aiming("robust")

y, u = lens.paraxial.marginal_ray()
px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for angle in ANGLES:
    for w in WAVES:
        rays = lens.trace_generic(0, angle / ANGLES[-1], px, py, w)
        ok = np.ravel(rays.i) > 0
        largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({
    "zemax_f": focal,
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": float(largest),
}))
