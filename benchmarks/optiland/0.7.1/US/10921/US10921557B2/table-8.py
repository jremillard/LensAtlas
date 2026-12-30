"""Miniature camera lens, 4 elements, 4.24 mm, f/2.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2729, 0.0052529, -0.014774, 0.12793, -0.3711, 0.57652, -0.45218, 0.14646),
    2: (1.0, -0.0025755, 0.034644, -0.063715, 0.064658, 0.11338, -0.26458, 0.16906),
    3: (0.1583, 0.0051071, -0.027331, 0.33775, -0.29187, -0.11049, 0.61445, -0.031843),
    4: (-1.6793, -0.038736, 0.065302, -0.27468, 0.47363, 0.34553, -1.5035, 1.1364),
    5: (1.0, -0.50813, -0.40837, 0.70937, -3.6356, 5.7777, -5.6836, 1.9258),
    6: (-99.0, -0.32412, 0.10694, -0.29913, 0.73142, -0.64339, 0.52849, -0.21021),
    7: (-31.154, -0.33189, 0.37837, -0.36551, 0.17376, -0.0088667, -0.015833, 0.0033429),
    8: (-99.0, -0.25663, 0.21153, -0.14462, 0.029478, 0.020314, -0.013612, 0.0023794),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2356, 0.5838, 1.537),  # 1
    (2.8072, 0.4938, None),
    (1.8648, 0.3456, 1.537),
    (2.0208, 0.4173, None),
    (-7.8367, 0.23, 1.622),  # 5
    (18.1585, 0.8396, None),
    (-3.2282, 0.3699, 1.537),
    (-639.0051, 0.113, None),
    (INF, 0.21, 1.517),
    (INF, 0.377, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10921557B2/table-8")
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
