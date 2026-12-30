"""Miniature camera lens, 5 elements, 4.09 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.25694, -0.0021741, -0.024708, 0.029221, -0.027185, 0.0, 0.0, 0.0),
    2: (5.9165, -0.041147, 0.15575, -0.21832, 0.088889, 0.0, 0.0, 0.0),
    4: (-18.964, -0.030203, 0.19745, -0.23573, 0.095328, 0.0023082, 0.0, 0.0),
    5: (-4.3391, 0.034655, 0.080831, -0.033235, -0.053639, 0.046311, 0.0, 0.0),
    6: (-6.7503, -0.0294, 0.0037572, 0.00034474, -0.0011997, -6.2985e-05, 0.0, 0.0),
    7: (-4.7028, -0.025983, -0.008705, 0.010541, -0.0061926, 0.0010508, 0.0, 0.0),
    8: (-200.0, -0.057196, 0.039909, -0.014143, 0.0027279, -0.0001422, 0.0, 0.0),
    9: (-2.0433, -0.053943, 0.03719, -0.016392, 0.01074, -0.0026841, 3.7312e-06, 4.9116e-05),
    10: (-11.418, -0.1632, 0.065582, -0.010699, 0.00034782, 9.1631e-05, -7.3929e-06, 0.0),
    11: (-4.3023, -0.094709, 0.035974, -0.010185, 0.0018927, -0.00020107, 9.0241e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.949, 0.538, 1.5447),  # 1
    (-21.407, -0.004, None),
    (INF, 0.054, None),
    (2.864, 0.28, 1.632),
    (1.463, 0.736, None),  # 5
    (2.489, 0.345, 1.5447),
    (2.58, 0.379, None),
    (-5.438, 0.724, 1.5447),
    (-1.782, 0.25, None),
    (1.738, 0.535, 1.5305),  # 10
    (0.991, 0.817, None),
    (INF, 0.145, 1.5163),
    (INF, 0.301648, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8885270B2/table-3")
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
