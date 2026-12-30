"""Wide-angle lens, 8 elements, 2.505 mm, f/1.801. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-14.281, -0.0015092, 3.2514e-05, 6.7589e-06, -4.0034e-06, 6.5918e-07, -4.9372e-08, 1.578e-09),
    4: (-0.14185, 0.0058538, -0.0014263, 0.00024081, -2.0301e-05, 3.1668e-07, 8.3961e-08, -4.6585e-09),
    5: (-1.3093, 0.011387, -0.0056786, 0.001848, -0.00036507, 4.3925e-05, -2.9448e-06, 8.4213e-08),
    6: (19.007, 0.00013031, -0.0018034, 0.00093814, -0.00023296, 3.2577e-05, -2.4368e-06, 7.4744e-08),
    9: (0.37806, -0.0057008, 0.00030077, -0.00016883, 5.1504e-05, -9.961e-06, 9.693e-07, -3.8653e-08),
    10: (-1.1565, 0.00033022, -0.00019353, 5.8647e-05, -1.9998e-05, 3.4987e-06, -3.3425e-07, 1.3007e-08),
    15: (-99.0, 0.0035634, 1.8051e-05, -4.118e-05, 8.9643e-06, -1.034e-06, 6.2087e-08, -1.5113e-09),
    16: (-26.16, -0.0062464, 0.0023632, -0.00044078, 5.8849e-05, -4.9779e-06, 2.3764e-07, -4.8267e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.88, 0.5, 2.2),  # 1
    (3.082, 2.844, None),
    (-7.833, 4.0, 1.8446),
    (-4.704, 0.427, None),
    (-2.983, 0.752, 1.5017),  # 5
    (22.482, 0.1, None),
    (12.383, 5.0, 2.0009),
    (42.757, 0.1, None),
    (4.094, 3.678, 1.507),
    (-5.392, 0.1, None),  # 10
    (13.847, 2.233, 1.4959),
    (-3.566, 0.0, None),
    (-3.566, 4.175, 1.8569),
    (24.526, 0.221, None),
    (24.222, 2.902, 1.7064),  # 15
    (-6.418, 0.5, None),
    (INF, 0.5, 1.5233),
    (INF, 2.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12800879B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
