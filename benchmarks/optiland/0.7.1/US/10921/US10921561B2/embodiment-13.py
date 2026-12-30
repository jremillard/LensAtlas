"""Camera lens, 7 elements, 3.95 mm, f/1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.7173, 0.014564, -0.027031, -0.01507, 0.059387, -0.10092, 0.096721, -0.051566, 0.014482, -0.0016948),
    2: (-17.1856, 0.0019481, -0.13622, 0.19596, -0.23579, 0.24832, -0.18376, 0.086385, -0.023246, 0.0027074),
    3: (-10.7044, 0.066151, -0.15438, 0.20215, -0.24907, 0.28234, -0.20529, 0.083034, -0.016346, 0.00098826),
    4: (-99.0, 0.028238, -0.3485, 0.83475, -1.2456, 1.259, -0.85286, 0.36772, -0.090829, 0.0097241),
    5: (-99.0, 0.14296, -0.54172, 1.2751, -1.9659, 2.0654, -1.487, 0.69849, -0.19096, 0.022957),
    6: (0.0483, 0.049651, -0.18507, 0.50569, -0.88251, 1.0649, -0.9108, 0.5235, -0.17805, 0.026708),
    7: (0.0, -0.039605, -0.068749, -0.075634, 0.68518, -1.4374, 1.6552, -1.0929, 0.38729, -0.057728),
    8: (-8.0448, 0.027179, -0.32705, 0.64079, -1.0984, 1.4433, -1.253, 0.68707, -0.21392, 0.028321),
    9: (-99.0, 0.0055931, -0.10853, 0.15175, -0.18744, 0.073278, 0.084564, -0.10548, 0.043908, -0.0066391),
    10: (13.4497, -0.20146, 0.085603, 0.076981, -0.20923, 0.18789, -0.08966, 0.023597, -0.0030437, 0.00012547),
    11: (-5.9464, 0.046247, -0.15928, 0.15912, -0.11328, 0.060517, -0.023524, 0.0058682, -0.00080199, 4.4954e-05),
    12: (0.0, 0.15339, -0.22412, 0.1211, -0.024458, -0.004818, 0.0036954, -0.00082668, 8.6828e-05, -3.6619e-06),
    13: (-0.76, 0.22145, -0.46091, 0.39214, -0.17867, 0.049373, -0.0085697, 0.0009169, -5.5441e-05, 1.4526e-06),
    14: (0.0, 0.17721, -0.30212, 0.20758, -0.079895, 0.018872, -0.0027992, 0.00025432, -1.2924e-05, 2.8087e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.3487, 0.3706, 1.54),  # 1
    (2.5446, 0.1788, None),
    (2.0823, 0.7299, 1.55),
    (-5.2706, 0.0551, None),
    (-492.9556, 0.22, 1.67),  # 5
    (2.9832, 0.3703, None),
    (69.3195, 0.3018, 1.55),
    (61.4217, 0.1582, None),
    (29.1018, 0.3763, 1.67),
    (6.4291, 0.2053, None),  # 10
    (1.608, 0.5246, 1.55),
    (10.2376, 0.7876, None),
    (-1.8123, 0.3, 1.54),
    (-657.63, 0.2474, None),
    (INF, 0.211, 1.52),  # 15
    (INF, 0.113, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10921561B2/embodiment-13")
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
