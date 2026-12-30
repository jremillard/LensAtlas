"""Projection lens, 4 elements, 1.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0001, 0.50519, -8.6079, 180.62, -724.5, -13482.0, 150820.0, -439270.0),
    2: (1.1798, -0.0098834, 5.8792, -75.804, 577.59, -1946.7, 2159.0, 0.0),
    3: (3.776, -0.31328, -29.784, 542.64, -5521.5, 29905.0, -81677.0, 90278.0),
    4: (-0.5883, -0.091581, 7.0852, -96.316, 639.12, -2242.8, 3941.2, -2649.3),
    5: (-2.5853, -0.37945, -1.0358, 6.5023, -10.028, 7.1498, -2.4795, 0.34191),
    6: (-0.7948, -1.1307, 4.5723, -10.24, 13.165, -9.0007, 3.0486, -0.40225),
    7: (-32.5486, -1.5099, 1.949, -0.97984, 0.064954, 0.15081, -0.063254, 0.0081228),
    8: (-25.6013, -0.4852, 0.029035, 0.40341, -0.40887, 0.19901, -0.048124, 0.0045537),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8778, 0.2651, 1.62),  # 1
    (1.292, 0.2754, None),
    (-1.1142, 0.5239, 1.53),
    (-0.5042, 0.4518, None),
    (-0.4792, 0.676, 1.62),  # 5
    (-0.7208, 0.03, None),
    (1.1466, 0.4123, 1.53),
    (1.01, 0.3455, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11385441B2/table-13")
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
