"""LensLibrary/Miyamoto1964: fisheye lens of 180 degrees. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVE = 0.5875618
# Optiland rejects a field of exactly 90 deg (singular tangent): 1e-4 deg short of it
ANGLES = (0.0, 60.0, 89.9999)

ROWS = [  # radius, thickness, (index, Abbe number) at the d line
    (47.91, 2.8, (1.5168, 64.2)),
    (18.85, 15.2, None),
    (48.4, 2.4, (1.4883, 70.4)),
    (8.88, 9.6, None),
    (-36.16, 0.8, (1.4883, 70.4)),
    (10.21, 3.6, (1.7865, 26.0)),
    (37.0, 2.0, None),
    (INF, 1.2, (1.5174, 59.0)),
    (INF, 3.0, None),
    (INF, 1.0, None),  # stop
    (3078.0, 0.8, (1.7865, 26.0)),
    (7.6, 8.8, (1.7445, 45.0)),
    (-13.0, 10.4, None),
    (110.0, 1.6, (1.7865, 26.0)),
    (14.17, 12.0, (1.7023, 41.0)),
    (-32.0, 1.5, (1.6686, 41.9)),
    (-26.98, 12.07646356, None),
]

lens = Optic("LensLibrary/Miyamoto1964")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 10,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 2.0)
lens.fields.set_type("angle")
for angle in ANGLES:
    lens.fields.add(y=angle)
lens.wavelengths.add(WAVE, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def value(x):
    return float(np.ravel(x)[0])


y, u = lens.paraxial.marginal_ray()
px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for angle in ANGLES:
    rays = lens.trace_generic(0, angle / ANGLES[-1], px, py, WAVE)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({
    "zemax_f": abs(value(lens.paraxial.f2())),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": float(largest),
}))
