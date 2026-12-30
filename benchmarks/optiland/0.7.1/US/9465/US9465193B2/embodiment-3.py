"""Miniature camera lens, 5 elements, 3.385 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.12689, -0.020716, 0.0033191, -0.095519, 0.073232, -0.11237, 0.0),
    2: (-82.506, 0.015087, -0.019787, -0.05289, -0.34053, 0.46899, 0.0),
    4: (98.151, 0.015263, 0.22676, -0.59637, 0.68513, -0.18012, 0.0),
    5: (-7.2366, 0.1298, 0.25181, -0.49181, 0.64065, 0.012023, 0.0),
    6: (-855.18, 0.0062616, -0.09369, 0.19217, -0.17087, -0.14146, 0.0),
    8: (-122.49, -0.059598, 0.022654, -0.23616, 0.11751, 0.10851, -0.18418),
    9: (12.551, -0.00055093, -0.024523, -0.0117, 0.025212, -0.019712, 0.0053291),
    10: (-15.118, -0.24414, 0.072152, 0.014196, -0.0078224, 0.00031412, 0.00012614),
    11: (-6.731, -0.14403, 0.058588, -0.021676, 0.0040813, -0.00028503, 6.4991e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2871, 0.623, 1.53556),  # 1
    (-5.1478, 0.0, None),
    (INF, 0.04, None),
    (11.0443, 0.3, 1.64),
    (1.6503, 0.2294, None),  # 5
    (9.5136, 0.355, 1.53556),
    (INF, 0.3257, None),
    (-3.101, 0.4616, 1.64),
    (-5.0681, 0.0635, None),
    (1.5041, 0.5686, 1.53556),  # 10
    (1.1996, 0.1631, None),
    (INF, 0.3, 1.62),
    (INF, 0.44, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9465193B2/embodiment-3")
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
