"""US11994747B2/example-10: miniature camera lens, 9 elements, 5.98 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.98 / 2
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.418, 0.752, (1.5443, 55.9)),  # 1: stop
    (19.698, 0.081, None),
    (4.078, 0.24, (1.6707, 19.2)),
    (2.879, 0.31, None),
    (-44.959, 0.25, (1.6707, 19.2)),  # 5
    (275.986, 0.318, None),
    (22.632, 0.459, (1.5443, 55.9)),
    (-136.952, 0.074, None),
    (-27.854, 0.337, (1.5443, 55.9)),
    (-57.094, 0.278, None),  # 10
    (14.144, 0.451, (1.5443, 55.9)),
    (-9.81, 0.356, None),
    (-2.867, 0.288, (1.6707, 19.2)),
    (-3.116, 0.05, None),
    (5.686, 0.35, (1.5443, 55.9)),  # 15
    (5.038, 0.609, None),
    (37.394, 0.925, (1.5443, 55.9)),
    (2.782, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.473, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.1692, -9.885e-04, -2.383e-03, 9.891e-04, -9.266e-04, -9.577e-05, 1.955e-04, -5.803e-05),
    2: (0.0, -3.003e-02, 3.738e-02, -3.047e-02, 1.609e-02, -5.313e-03, 8.738e-04, -5.852e-05),
    3: (-21.64, -3.221e-02, 3.069e-02, -8.889e-03, 4.696e-03, -1.666e-03, 4.574e-05, 5.53e-05),
    4: (-9.345, -4.38e-04, -3.804e-04, 2.041e-02, -4.171e-03, 3.848e-04, -1.169e-03, 4.521e-04),
    5: (0.0, 4.632e-02, -6.528e-03, 9.725e-03, 3.926e-03, -3.907e-03, -4.36e-04, 4.414e-04),
    6: (0.0, 5.141e-02, -6.3e-04, 4.347e-03, 2.157e-03, 1.388e-03, -3.468e-03, 9.951e-04),
    7: (0.0, -2.524e-02, -5.482e-03, 4.551e-03, -1.146e-03, 2.075e-04, 4.119e-04, -1.143e-04),
    8: (0.0, -3.744e-02, -1.162e-02, -4.595e-03, 3.567e-03, 3.278e-05, -2.869e-05, -4.915e-05),
    9: (0.0, -2.778e-02, -1.043e-02, 1.666e-03, 5.376e-05, 4.018e-04, 1.787e-04, -9.982e-05),
    10: (0.0, -4.973e-02, -3.544e-03, 3.234e-03, 1.595e-04, -2.31e-04, -3.828e-05, 2.081e-05),
    11: (0.0, -3.758e-02, -5.607e-03, -4.732e-03, 2.533e-04, 6.225e-04, 3.274e-05, -5.463e-05),
    12: (0.0, -2.913e-02, 7.776e-03, -4.37e-03, -6.348e-04, 1.119e-03, -2.943e-04, 2.354e-05),
    13: (0.687, -6.137e-02, 2.734e-02, -9.958e-03, 4.133e-03, -7.29e-04, 2.834e-05, 2.98e-06),
    14: (-1.938, -4.662e-02, 1.116e-02, -5.938e-03, 2.518e-03, -3.785e-04, 1.613e-05, 1.499e-07),
    15: (0.0, -2.107e-02, -4.638e-03, 8.48e-04, 1.078e-04, -7.181e-05, 8.673e-06, -2.519e-07),
    16: (0.0, -3.457e-02, 4.179e-03, -7.238e-04, 5.924e-05, -4.153e-06, 2.673e-07, 1.739e-09),
    17: (0.0, -8.485e-02, 1.706e-02, -1.786e-03, 1.417e-04, -8.674e-06, 3.105e-07, -4.162e-09),
    18: (-8.023, -4.193e-02, 1.124e-02, -2.065e-03, 2.358e-04, -1.585e-05, 5.737e-07, -8.598e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11994747B2/example-10")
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
