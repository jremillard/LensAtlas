"""US9417432B2/example-6: miniature camera lens, 5 elements, 4.564 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.564 / 2.04
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (1.985, 0.656, (1.5438, 55.57)),
    (-44.041, 0.071, None),
    (4.656, 0.2, (1.6349, 23.97)),
    (1.9, 0.545, None),  # 5
    (17.604, 0.789, (1.5346, 56.16)),
    (-12.132, 0.584, None),
    (100.0, 0.525, (1.5348, 55.66)),
    (-2.328, 0.605, None),
    (-12.184, 0.5, (1.5348, 55.66)),  # 10
    (1.786, 0.32, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.549, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 9.328e-03, -8.81e-03, 1.682e-02, -8.126e-03, 2.096e-03, 0.0, 0.0),
    3: (0.0, 1.345e-02, 2.967e-02, -2.014e-02, -1.478e-03, 1.406e-03, 0.0, 0.0),
    4: (0.0, -1.082e-01, 1.624e-01, -1.366e-01, 4.25e-02, -5.303e-03, 0.0, 0.0),
    5: (0.0, -1.233e-01, 1.586e-01, -1.138e-01, 3.296e-02, -2.819e-05, 0.0, 0.0),
    6: (0.0, -4.5e-02, 2.751e-02, -2.136e-02, 1.261e-02, -2.167e-03, 0.0, 0.0),
    7: (0.0, -3.71e-02, -2.382e-02, 2.114e-02, -9.663e-03, 2.083e-03, 0.0, 0.0),
    8: (0.0, 3.656e-02, -3.679e-02, 1.176e-02, -2.875e-03, 3.193e-04, 0.0, 0.0),
    9: (-5.05, 5.38e-02, -3.186e-02, 9.143e-03, -1.15e-03, 4.356e-05, 1.088e-06, 0.0),
    10: (0.0, -8.915e-02, 7.584e-03, 7.44e-03, -2.312e-03, 2.966e-04, -1.843e-05, 4.563e-07),
    11: (-6.142, -6.515e-02, 2.05e-02, -4.684e-03, 7.389e-04, -7.743e-05, 4.67e-06, -1.18e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9417432B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
