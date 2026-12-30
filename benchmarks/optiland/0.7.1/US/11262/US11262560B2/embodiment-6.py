"""Infrared lens with four plastic lenses, 4 elements, 2.13 mm, f/1.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-1.5539, -0.073183, 0.74812, -2.9382, 5.9951, -7.0432, 3.6532, -0.55724),
    4: (44.217, 0.03759, -0.78659, 1.6492, -3.0834, 3.7445, -2.4191, 0.61981),
    5: (1.9654, 0.23977, -1.2668, 4.9472, -9.1729, 10.124, -6.1045, 1.5413),
    6: (0.72181, 0.34334, -0.88049, 3.4713, -5.8989, 6.6746, -4.5191, 1.1861),
    7: (2.3708, 0.56999, -0.68191, -1.2507, 8.5421, -16.813, 16.284, -6.3432),
    8: (-1.2035, -0.28058, 1.7406, -6.2547, 13.265, -15.684, 9.7672, -2.3563),
    9: (-17.178, -0.38482, 0.51407, -4.5068, 16.125, -28.312, 24.529, -8.5204),
    10: (-10.298, 0.20857, -1.6207, 3.5327, -4.3409, 3.0474, -1.1422, 0.1746),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (INF, -0.05, None),
    (1.359, 0.624, 1.6228),
    (7.265, 0.107, None),
    (-2.34, 0.335, 1.6228),  # 5
    (-1.7, 0.231, None),
    (-1.689, 0.349, 1.6228),
    (-1.55, 0.038, None),
    (1.135, 0.328, 1.6228),
    (0.867, 0.341, None),  # 10
    (INF, 0.21, 1.51),
    (INF, 0.45, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11262560B2/embodiment-6")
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
