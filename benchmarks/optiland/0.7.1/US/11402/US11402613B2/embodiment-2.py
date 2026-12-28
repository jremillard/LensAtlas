"""US11402613B2/embodiment-2: miniature camera lens, 6 elements, 3.516 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.516 / 2.8
HALF_FIELD = 42.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.371, 0.466, (1.5439, 55.95)),
    (3.139, 0.107, None),
    (5.972, 0.54, (1.5439, 55.95)),
    (-11.77, 0.291, None),  # 5
    (-2.624, 0.3, (1.5672, 37.49)),
    (-0.854, 0.055, None),
    (-1.129, 0.281, (1.6713, 19.24)),
    (3.702, 0.151, None),
    (3.858, 0.678, (1.6713, 19.24)),  # 10
    (-3.089, 0.173, None),
    (12.097, 0.517, (1.5843, 28.25)),
    (1.358, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.252, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.66028, -7.5865e-02, 2.2542e-01, -1.3738e+00, 2.0135e+00, -4.6573e-01, 6.0412e-01, -3.1561e+00, 0.0, 0.0),
    3: (0.0, -9.9925e-02, 2.6304e-02, -1.5862e+00, 2.3436e+00, 7.2658e-02, 1.1755e+00, -1.5932e-01, 0.0, 0.0),
    4: (0.0, -9.6191e-02, 6.5569e-02, -1.7785e+00, 2.6442e+00, 1.4779e+00, -6.0193e-01, -9.8474e-02, 0.0, 0.0),
    5: (0.0, -5.79e-02, -2.9526e-01, 7.5229e-01, -1.2837e+00, -4.4174e-01, 2.7688e-01, 2.7999e+00, 0.0, 0.0),
    6: (5.1997, -1.7567e-01, 7.4315e-02, -2.6566e-01, 2.265e-01, -4.3297e-01, -1.6103e+00, -1.0716e+00, 0.0, 0.0),
    7: (-11.973, -2.0682e-01, 5.6213e-02, 2.0435e-02, 2.3463e-02, -2.7589e-01, -1.9683e-01, 3.7555e-01, 0.0, 0.0),
    8: (-23.939, -9.5064e-02, 5.3601e-02, -9.3863e-01, 1.7132e+00, -2.4615e+00, 2.313e+00, -7.8089e-01, 0.0, 0.0),
    9: (0.0, -2.6828e-01, 5.6293e-01, -1.4131e+00, 1.878e+00, -1.4911e+00, 6.2987e-01, -1.0221e-01, 0.0, 0.0),
    10: (0.0, -4.5284e-02, -1.8608e-02, -6.6961e-02, 1.3029e-01, -1.2553e-01, 5.005e-02, -6.7016e-03, 0.0, 0.0),
    11: (-5.6777, 2.4922e-01, -5.4174e-01, 5.3606e-01, -2.8405e-01, 8.2899e-02, -1.2533e-02, 7.6411e-04, 0.0, 0.0),
    12: (17.543, -1.0823e-01, -2.943e-01, 3.7774e-01, -1.7415e-01, 2.3731e-02, 8.9193e-03, -4.1696e-03, 6.4677e-04, -3.6399e-05),
    13: (-2.9488, -2.1706e-01, 8.2548e-02, 2.5533e-02, -4.4412e-02, 2.2628e-02, -6.3073e-03, 1.0241e-03, -9.0833e-05, 3.4034e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402613B2/embodiment-2")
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
