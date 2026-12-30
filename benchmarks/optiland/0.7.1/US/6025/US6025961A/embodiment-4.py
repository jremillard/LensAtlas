"""Zoom lens, 6 elements, 3.3 to 9.4 mm, f/1.98 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.16  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (15.308, 0.8, 2.000459),
    2: (5.977, 2.621, 1.999839),
    3: (0.45, 5.698, 1.999351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.00036037, 6.1222e-05, -9.3657e-06, 9.8907e-07, -2.6007e-08),
    6: (0.0, -0.0014328, 0.00011578, -2.6863e-05, 2.6675e-06, -9.9213e-08),
    12: (0.0, -0.00025302, -0.00051788, 0.00043083, -0.00010673, 9.4595e-06),
    13: (0.0, 0.001601, -0.00094927, 0.00056477, -0.00013114, 1.1264e-05),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (8.328, 0.5, 1.6228),  # 1
        (4.691, 1.314, None),
        (9.715, 0.4, 1.7545),
        (4.322, 1.311, None),
        (13.436, 2.224, 1.84666),  # 5
        (42.562, d6, None),
        (6.027, 1.65, 1.48749),
        (22.029, 0.4, None),
        (INF, 0.4, None),
        (5.506, 3.745, 1.48749),  # 10
        (-5.158, 0.144, None),
        (-4.419, 2.404, 1.84666),
        (-8.557, d13, None),
        (INF, 4.2, 1.54426),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-4")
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
