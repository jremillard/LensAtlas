"""US10191248B2/example-6: miniature camera lens, 7 elements, 7.05 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.05 / 2.01
HALF_FIELD = 35.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.543, None),  # 1: stop
    (3.137, 0.974, (1.5438, 55.57)),
    (-304.981, 0.025, None),
    (4.311, 0.333, (1.6391, 23.25)),
    (2.561, 1.037, None),  # 5
    (32.141, 0.464, (1.5348, 55.66)),
    (-56.524, 0.025, None),
    (-312.099, 0.938, (1.5348, 55.66)),
    (134.541, 0.595, None),
    (200.0, 0.708, (1.5348, 55.66)),  # 10
    (-3.532, 0.025, None),
    (-16.516, 1.218, (1.6142, 25.58)),
    (60.969, 0.761, None),
    (-36.624, 0.651, (1.5348, 55.66)),
    (3.386, 0.34, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.601, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.961e-03, -5.326e-04, 3.341e-04, -4.656e-05, 0.0, 0.0, 0.0),
    3: (0.0, 4.675e-03, 1.912e-03, -8.674e-04, 6.886e-05, 0.0, 0.0, 0.0),
    4: (0.0, -2.514e-02, 1.154e-02, -3.234e-03, 3.084e-04, 0.0, 0.0, 0.0),
    5: (0.0, -3.275e-02, 1.244e-02, -3.247e-03, 3.823e-04, 0.0, 0.0, 0.0),
    6: (0.0, -5.063e-03, -2.029e-03, 2.071e-04, -6.583e-05, 0.0, 0.0, 0.0),
    7: (0.0, -3.506e-03, -2.38e-03, 1.621e-04, -2.418e-05, 0.0, 0.0, 0.0),
    8: (0.0, -6.421e-03, -1.911e-04, 4.698e-05, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.295e-02, -4.765e-04, -2.737e-05, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.118e-02, 2.866e-03, -9.384e-04, 6.259e-05, 0.0, 0.0, 0.0),
    11: (-3.168, 1.642e-03, 1.672e-03, -6.246e-04, 4.798e-05, 0.0, 0.0, 0.0),
    12: (0.0, 5.036e-03, -5.603e-04, -9.471e-04, 3.025e-04, -4.211e-05, 2.131e-06, 0.0),
    13: (0.0, 5.811e-03, -4.154e-03, 8.805e-04, -1.129e-04, 8.777e-06, -3.859e-07, 7.448e-09),
    14: (0.0, -2.504e-02, 9.899e-04, 3.887e-04, -5.23e-05, 2.665e-06, -5.665e-08, 3.334e-10),
    15: (-5.344, -2.118e-02, 2.712e-03, -2.426e-04, 1.43e-05, -4.662e-07, 6.201e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191248B2/example-6")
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
