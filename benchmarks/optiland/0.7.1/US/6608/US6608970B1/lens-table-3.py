"""Zoom lens, 8 elements, 39.28 to 120.82 mm, f/5.6 to 12.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (10.03, 8.060714),
    2: (4.8, 30.00216),
    3: (1.81, 68.63649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 0.00010801, -9.9814e-07, 2.161e-08, -1.8577e-10),
    11: (0.0, -5.1159e-07, -1.7303e-06, 1.9012e-08, -2.6971e-10),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.8941, 2.6996, 1.56384),  # 1
        (844.3921, 1.5, None),
        (-16.2341, 3.0999, 1.83481),
        (26.6, 3.7093, 1.48749),
        (-13.0263, 0.2, None),  # 5
        (53.0097, 3.1619, 1.54072),
        (-10.669, 1.6, 1.816),
        (-17.7, 1.0, None),
        (INF, d9, None),
        (-36.2094, 2.852, 1.58423),  # 10
        (-22.0119, 2.6385, None),
        (-10.1006, 1.3, 1.52542),
        (-15.3934, 2.9406, None),
        (-10.4837, 1.5, 1.72916),
        (-32.0284, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6608970B1/lens-table-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
