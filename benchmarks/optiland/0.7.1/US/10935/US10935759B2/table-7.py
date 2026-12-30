"""Miniature camera lens, 7 elements, 4.26 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.2942, -0.00485, 0.02572, -0.05394, 0.05976, -0.03742, 0.01188, -0.00168, 0.0),
    2: (-26.42663, -0.04904, 0.0337, -0.04307, 0.04756, -0.03914, 0.01792, -0.00335, 0.0),
    3: (-46.02958, -0.06287, 0.03147, 0.04271, -0.07462, 0.03878, -0.00098, -0.00266, 0.0),
    4: (-3.83612, -0.09868, 0.14606, -0.05162, -0.07986, 0.10482, -0.05746, 0.01707, 0.0),
    5: (-7.96792, -0.03667, 0.13421, -0.44544, 0.81675, -0.8873, 0.48103, -0.09591, 0.0),
    6: (0.0, -0.02632, -0.03356, -0.01791, 0.14981, -0.28097, 0.20226, -0.04838, 0.0),
    7: (-99.0, 0.03839, -0.16835, 0.3085, -0.43574, 0.46111, -0.36123, 0.17737, -0.03731),
    8: (-99.0, 0.04079, -0.11937, 0.07151, 0.05196, -0.11331, 0.06686, -0.01318, 0.0),
    9: (-53.47803, 0.06645, -0.25595, 0.22253, 0.02808, -0.27353, 0.25967, -0.10642, 0.01665),
    10: (-38.70698, 0.14059, -0.45158, 0.53595, -0.39816, 0.17621, -0.04089, 0.0038, 0.0),
    11: (30.85969, 0.22784, -0.41025, 0.36835, -0.23652, 0.08963, -0.01736, 0.00134, 0.0),
    12: (28.54414, 0.09258, -0.10243, 0.03965, -0.01112, 0.00244, -0.00032, 2e-05, 0.0),
    13: (-2.27042, -0.27281, 0.10046, -0.01646, 0.00105, 4e-05, -1e-05, 0.0, 0.0),
    14: (-1.0112, -0.26985, 0.14197, -0.0624, 0.019, -0.00366, 0.00042, -3e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.836, 0.76, 1.544),  # 1
    (4.339, 0.1, None),
    (3.744, 0.2, 1.661),
    (2.524, 0.158, None),
    (2.824, 0.365, 1.544),  # 5
    (4.378, 0.204, None),
    (11.403, 0.28, 1.544),
    (78.793, 0.266, None),
    (15.196, 0.296, 1.65),
    (34.227, 0.273, None),  # 10
    (12.665, 0.491, 1.614),
    (12.46, 0.202, None),
    (2.424, 0.632, 1.537),
    (1.483, 0.189, None),
    (INF, 0.11, 1.518),  # 15
    (INF, 0.645, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10935759B2/table-7")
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
