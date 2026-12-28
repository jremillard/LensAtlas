"""US10203482B2/example-8: miniature camera lens, 6 elements, 3.89 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.89 / 2.24
HALF_FIELD = 38.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.266, None),  # 1: stop
    (1.426, 0.587, (1.5443, 55.86)),
    (5.934, 0.036, None),
    (7.067, 0.223, (1.6391, 23.25)),
    (3.009, 0.273, None),  # 5
    (5.729, 0.354, (1.5348, 55.66)),
    (8.689, 0.282, None),
    (16.553, 0.32, (1.6391, 23.25)),
    (10.022, 0.263, None),
    (18.021, 0.505, (1.5348, 55.66)),  # 10
    (-1.336, 0.055, None),
    (-9.729, 0.508, (1.5348, 55.66)),
    (1.099, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.585, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9949, 3.632e-02, 4.791e-02, -1.651e-01, 2.595e-01, -1.832e-01, 0.0, 0.0),
    3: (0.0, -3.296e-01, 7.065e-01, -8.135e-01, 2.98e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.707e-01, 9.815e-01, -1.067e+00, 3.925e-01, 5.971e-02, 0.0, 0.0),
    5: (-14.24, -5.621e-02, 4.59e-01, -4.713e-01, 2.565e-01, 2.688e-02, 0.0, 0.0),
    6: (0.0, -1.637e-01, 1.183e-01, -1.748e-01, 1.731e-01, -3.747e-05, 0.0, 0.0),
    7: (0.0, -9.995e-02, -1.041e-01, 2.3e-01, -2.959e-01, 1.764e-01, 0.0, 0.0),
    8: (0.0, -7.894e-02, -1.053e-01, 3.001e-01, -4.832e-01, 3.357e-01, -8.881e-02, 0.0),
    9: (0.0, -1.144e-01, -1.465e-02, 1.013e-01, -1.381e-01, 9.738e-02, -3.325e-02, 4.218e-03),
    10: (0.0, 5.526e-02, -8.701e-02, 3.153e-04, 5.016e-03, 8.967e-05, 0.0, 0.0),
    11: (-9.015, 1.327e-01, -5.089e-02, -4.242e-02, 3.217e-02, -7.607e-03, 5.869e-04, 5.27e-06),
    12: (0.0, -1.128e-01, 2.299e-02, 1.862e-02, -9.583e-03, 1.708e-03, -1.103e-04, -9.641e-08),
    13: (-8.353, -1.186e-01, 6.874e-02, -3.235e-02, 1.007e-02, -1.93e-03, 2.029e-04, -8.825e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10203482B2/example-8")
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
