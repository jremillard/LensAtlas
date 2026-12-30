"""Telephoto lens, 7 elements, 15.6 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.622, 0.00105, 9.7e-05, -3.28e-07, 1e-06, -3.04e-08),
    5: (0.0, 0.00281, -1e-06, 3.82e-07, -2e-06, 1.19e-07),
    6: (0.0, -0.00566, 0.000769, -6.1e-05, 3e-06, -1.42e-08),
    7: (0.0, -0.0113, 0.000658, -0.000207, 5.7e-05, -3e-06),
    8: (0.0, -0.00852, 0.00148, -0.000189, -1.7e-05, 9e-06),
    9: (0.0, -0.0114, 0.00243, -0.000378, 5e-06, 5e-06),
    10: (0.0, -0.0111, -1.9e-05, 0.000737, -0.000193, 1.2e-05),
    11: (0.0, -0.0143, 0.00116, 0.000873, -0.000135, -8e-06),
    12: (0.0, -0.017, 0.00138, 0.000383, 1.2e-05, -3e-06),
    13: (0.0, -0.0142, 0.000724, 0.000482, -6.5e-05, 1.3e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.25, 1.5167),  # 1
    (INF, 2.25, 1.5167),
    (INF, 1.0, None),
    (3.8431725, 2.022982, 1.537),
    (-8.382301, 0.037431, None),  # 5
    (-27.19506, 0.967253, 1.621),
    (3.1050234, 0.784945, None),
    (4.7537732, 0.771871, 1.679),
    (-50.87882, 0.038269, None),
    (14.520609, 0.45, 1.621),  # 10
    (2.878257, 1.576073, None),
    (4.0295198, 0.535141, 1.547),
    (5.5923437, 1.657499, None),
    (INF, 0.11, None),
    (INF, 5.548538, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11662552B2/table-5")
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
