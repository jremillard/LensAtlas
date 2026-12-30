"""Miniature camera lens, 5 elements, 3.363 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.0082623, 0.12189, -0.24013, -0.15752, 0.43467, 0.94646, -1.9429),
    2: (0.0, -0.049581, -0.035808, 0.3346, -0.15252, -1.5352, -2.4879, 1.7228),
    3: (0.0, 0.071731, 0.16497, 0.061642, 0.010402, -0.60268, -4.1321, 6.6338),
    4: (46.998, 0.14771, 0.1855, 0.28288, 0.063614, -1.2325, -0.23171, 6.3813),
    5: (-10.748, -0.26723, 0.091523, 0.10734, -0.016313, 0.29287, 0.4879, -1.5905),
    6: (146.08, -0.20219, -0.032654, 0.090312, 0.12098, 0.091563, 0.0033334, -26.678),
    7: (7.3348, -0.0052239, -0.015559, -0.36949, 0.0015112, 0.0043701, 0.0046458, 0.0042487),
    8: (-3.5756, -0.057233, 0.077914, -0.038471, 0.0035527, -0.00038246, 0.00075333, -0.00021348),
    9: (-4.1573, -0.034951, 0.012774, 0.00051979, -0.00028607, -1.6272e-05, -2.1661e-06, 1.4985e-06),
    10: (-53.959, -0.057688, 0.014071, -0.0040478, 0.00040001, -3.3152e-05, 2.6534e-07, 1.345e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.12491, 0.483, 1.5441),  # 1
    (7.61015, 0.079, None),
    (-7.69938, 0.199, 1.6422),
    (5.35662, 0.253, None),
    (8.22718, 0.202, 1.6422),  # 5
    (11.11744, 0.432, None),
    (-3.56285, 0.47, 1.5441),
    (-1.10357, 0.409, None),
    (-1.72267, 0.31, 1.5352),
    (3.03581, 0.4, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.288, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9772474B2/embodiment-1")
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
