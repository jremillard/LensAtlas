"""US10191248B2/example-2: miniature camera lens, 7 elements, 7.24 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.24 / 1.78
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.737, None),  # 1: stop
    (3.194, 1.306, (1.5438, 55.57)),
    (-99.0, 0.025, None),
    (4.434, 0.336, (1.6391, 23.25)),
    (2.572, 0.899, None),  # 5
    (61.967, 0.537, (1.5348, 55.66)),
    (-18.462, 0.025, None),
    (99.0, 0.643, (1.5348, 55.66)),
    (84.0, 0.709, None),
    (-12.706, 0.59, (1.5348, 55.66)),  # 10
    (-3.032, 0.025, None),
    (-11.488, 1.497, (1.6142, 25.58)),
    (-44.493, 0.417, None),
    (-99.0, 0.78, (1.5348, 55.66)),
    (3.131, 0.34, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.713, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.211e-03, -6.238e-04, 2.808e-04, -3.399e-05, 0.0, 0.0, 0.0),
    3: (0.0, 4.682e-03, 1.88e-03, -8.34e-04, 6.919e-05, 0.0, 0.0, 0.0),
    4: (0.0, -2.511e-02, 1.163e-02, -3.26e-03, 3.051e-04, 0.0, 0.0, 0.0),
    5: (0.0, -3.283e-02, 1.227e-02, -3.279e-03, 3.588e-04, 0.0, 0.0, 0.0),
    6: (0.0, -3.311e-03, -2.017e-03, 2.197e-04, -6.487e-05, 0.0, 0.0, 0.0),
    7: (0.0, -2.853e-03, -2.357e-03, 1.569e-04, -2.318e-05, 0.0, 0.0, 0.0),
    8: (0.0, -6.946e-03, -9.364e-05, 5.12e-05, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -9.118e-03, -6.852e-04, -4.378e-05, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -6.338e-03, 3.004e-03, -9.952e-04, 6.164e-05, 0.0, 0.0, 0.0),
    11: (-3.1, 1.866e-03, 1.891e-03, -6.108e-04, 4.524e-05, 0.0, 0.0, 0.0),
    12: (0.0, 6.205e-03, -5.199e-04, -9.594e-04, 3.024e-04, -4.213e-05, 2.16e-06, 0.0),
    13: (0.0, 6.366e-03, -4.132e-03, 8.854e-04, -1.129e-04, 8.766e-06, -3.874e-07, 7.45e-09),
    14: (0.0, -2.394e-02, 9.367e-04, 3.871e-04, -5.232e-05, 2.667e-06, -5.647e-08, 3.325e-10),
    15: (-6.544, -1.926e-02, 2.621e-03, -2.44e-04, 1.436e-05, -4.627e-07, 6.113e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191248B2/example-2")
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
