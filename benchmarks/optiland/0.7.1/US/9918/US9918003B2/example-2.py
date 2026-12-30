"""Miniature camera lens, 6 elements, 5.2 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-90.0, 0.00168209, 2.18378e-05),
    2: (1.56201, 0.000231919, 2.49857e-05),
    3: (15.6344, -0.00230989, -0.000390307),
    4: (-90.0, 0.000876797, -0.000309096),
    6: (-90.0, 0.000722417, 0.000169814),
    7: (-52.8938, 0.00320245, 0.00026331),
    8: (-33.1531, 0.0033248, -1.76152e-05),
    9: (-1.14135, -0.000815775, 3.19305e-06),
    10: (-8.67401, 0.00226418, -0.000363267),
    11: (2.68548, -0.00216758, -4.66522e-05),
    12: (90.0, -0.00867976, 0.000691067),
    13: (-5.35623, 0.000973749, 0.000724657),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-42.834, 1.3, 1.72916),  # 1
    (3.863, 1.95, None),
    (10.061, 1.4, 1.5924),
    (-254.805, 0.97, None),
    (INF, 0.2, None),  # 5
    (60.619, 0.8, 1.80518),
    (15.022, 0.2, None),
    (12.585, 1.2, 1.64),
    (-6.869, 1.35, None),
    (6.405, 1.8, 1.5924),  # 10
    (-9.227, 1.28, None),
    (42.308, 1.0, 1.84666),
    (4.861, 4.541547, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9918003B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
