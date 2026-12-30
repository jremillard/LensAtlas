"""Miniature camera lens, 7 elements, 1.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.097  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (29.8481, 0.38796, -0.36084, 0.35839, -0.21437, 0.058541, 0.0, 0.0),
    2: (-26.7911, 0.85178, -0.63294, 2.4771, -5.0508, 7.8361, 0.0, 0.0),
    3: (-0.7981, 0.14237, -0.39344, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-43.5341, -0.59247, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (5.8071, -0.55016, -0.55965, 1.5411, -6.8697, 14.518, -11.482, 0.0),
    6: (-9.5225, -0.12506, -0.17577, -0.085824, 0.15768, -0.046567, 0.0, 0.0),
    7: (2.1246, -0.39596, 0.69329, -1.2832, 2.2407, -3.3563, 2.8091, -0.9509),
    8: (-0.2684, -1.0195, 5.3471, -15.073, 26.417, -26.966, 14.51, -3.1636),
    9: (3.2815, -1.0801, 6.1707, -17.522, 30.879, -32.129, 17.983, -4.1995),
    10: (4.5658, -0.015465, 0.2444, -1.2431, 2.5177, -2.0136, 0.61414, -0.038808),
    11: (-2.3012, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-29.4346, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-0.8768, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-2.6137, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (100.0, 0.335, 1.78),  # 1
    (2.9147, 0.3552, None),
    (11.6815, 0.5262, 1.55),
    (-6.2859, 0.04, None),
    (2.0576, 0.25, 1.67),  # 5
    (1.7717, 0.05, None),
    (1.8353, 0.8601, 1.55),
    (-1.2844, 0.0482, None),
    (-2.2728, 0.25, 1.67),
    (-3.7684, 0.1565, None),  # 10
    (25.0259, 0.2879, 1.65),
    (21.8734, 0.03, None),
    (0.6864, 0.2992, 1.54),
    (0.5073, 0.6545, None),
    (INF, 0.21, 1.52),  # 15
    (INF, 0.3, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12164082B2/embodiment-5")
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
