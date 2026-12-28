"""US10191248B2/example-5: miniature camera lens, 7 elements, 7.07 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.07 / 2.08
HALF_FIELD = 35.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.763, None),  # 1: stop
    (3.124, 1.196, (1.5438, 55.57)),
    (22.29, 0.342, None),
    (-6.797, 0.26, (1.6391, 23.25)),
    (-100.0, 0.389, None),  # 5
    (4.544, 0.282, (1.5348, 55.66)),
    (5.738, 0.361, None),
    (9.604, 0.713, (1.5348, 55.66)),
    (21.488, 0.766, None),
    (-8.892, 0.672, (1.5438, 55.57)),  # 10
    (-3.007, 0.03, None),
    (-31.825, 1.15, (1.6142, 25.58)),
    (39.416, 0.843, None),
    (-100.0, 0.651, (1.5348, 55.66)),
    (3.196, 0.34, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.608, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 6.774e-04, -2.737e-04, 2.628e-04, -7.102e-05, 0.0, 0.0, 0.0),
    3: (0.0, 2.353e-03, -6.591e-04, -4.045e-04, -5.296e-05, 0.0, 0.0, 0.0),
    4: (0.0, 3.31e-02, -1.296e-02, 2.525e-03, -2.68e-04, 0.0, 0.0, 0.0),
    5: (0.0, 2.99e-02, -1.204e-02, 2.946e-03, -2.065e-04, 0.0, 0.0, 0.0),
    6: (0.0, -7.78e-03, -3.417e-03, 1.118e-04, 7.835e-05, 0.0, 0.0, 0.0),
    7: (0.0, -4.218e-03, -3.03e-03, 1.352e-04, 7.224e-05, 0.0, 0.0, 0.0),
    8: (0.0, -1.063e-02, -2.298e-04, 4.425e-05, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.09e-02, -3.063e-04, -1.676e-04, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -7.975e-03, 3.573e-03, -1.026e-03, 5.987e-05, 0.0, 0.0, 0.0),
    11: (-2.027, 6.022e-04, 1.601e-03, -6.439e-04, 5.865e-05, 0.0, 0.0, 0.0),
    12: (0.0, 1.995e-03, -5.653e-04, -9.592e-04, 3.05e-04, -4.153e-05, 2.095e-06, 0.0),
    13: (0.0, 2.804e-03, -4.002e-03, 8.779e-04, -1.135e-04, 8.707e-06, -3.764e-07, 7.374e-09),
    14: (0.0, -2.777e-02, 8.375e-04, 3.958e-04, -5.174e-05, 2.678e-06, -5.554e-08, 1.926e-10),
    15: (-6.107, -2.042e-02, 2.641e-03, -2.41e-04, 1.421e-05, -4.664e-07, 6.392e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191248B2/example-5")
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
