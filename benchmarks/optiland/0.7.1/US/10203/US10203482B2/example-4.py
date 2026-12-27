"""US10203482B2/example-4: miniature camera lens, 6 elements, 4.26 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.26 / 2.2
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.264, None),  # 1: stop
    (1.692, 0.61, (1.5443, 55.86)),
    (9.965, 0.066, None),
    (9.192, 0.24, (1.6503, 21.54)),
    (3.58, 0.295, None),  # 5
    (6.486, 0.458, (1.5348, 55.66)),
    (11.687, 0.322, None),
    (-10.403, 0.346, (1.6391, 23.25)),
    (100.0, 0.209, None),
    (10.132, 0.609, (1.5348, 55.66)),  # 10
    (-1.176, 0.02, None),
    (-12.263, 0.586, (1.5348, 55.66)),
    (0.997, 0.35, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.751, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.14e-02, 2.003e-02, -8.841e-02, 1.001e-01, -5.931e-02, 0.0, 0.0),
    3: (0.0, -2.355e-01, 4.4e-01, -4.256e-01, 1.269e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.247e-01, 7.636e-01, -7.201e-01, 2.722e-01, -1.222e-02, 0.0, 0.0),
    5: (0.0, -2.093e-01, 5.165e-01, -5.112e-01, 2.929e-01, -6.154e-02, 0.0, 0.0),
    6: (0.0, -1.957e-01, 1.28e-01, -1.771e-01, 2.03e-01, -5.938e-02, 0.0, 0.0),
    7: (0.0, -1.018e-01, -5.208e-02, 7.071e-02, -3.804e-02, 2.315e-02, 0.0, 0.0),
    8: (0.0, -6.768e-02, 1.315e-02, -2.011e-02, -1.865e-03, 2.094e-02, -9.781e-03, 0.0),
    9: (0.0, -1.478e-01, 1.509e-01, -1.931e-01, 1.782e-01, -9.064e-02, 2.344e-02, -2.462e-03),
    10: (0.0, -2.75e-03, -1.134e-02, -7.92e-03, 1.722e-03, 0.0, 0.0, 0.0),
    11: (-7.797, 5.95e-02, -7.888e-04, -1.052e-02, -2.255e-03, 3.285e-03, -8.406e-04, 6.77e-05),
    12: (0.0, -9.737e-02, 2.05e-02, 1.037e-02, -5.002e-03, 7.7e-04, -4.159e-05, 0.0),
    13: (-7.557, -8.533e-02, 4.115e-02, -1.547e-02, 3.789e-03, -5.726e-04, 4.742e-05, -1.621e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10203482B2/example-4")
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
