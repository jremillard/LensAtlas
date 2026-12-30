"""Zoom lens, 9 elements, 28.50 to 138.00 mm, f/5.3 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (1.88, 3.6, 12.06, 8.311145),
    2: (9.44, 3.6, 2.85, 43.105001),
    3: (15.1, 0.3, 6.21, 37.517958),
    4: (15.59, 0.3, 3.48, 67.965905),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 3.0189e-05, 3.6711e-07, -4.2456e-09),
    10: (0.0, 0.00015502, 1.0025e-06, -1.0973e-08),
    13: (0.0, 5.1569e-05, 9.4227e-07, 7.6974e-09),
    14: (0.0, -1.9688e-05, 1.1413e-06, 6.0275e-09),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-32.378, 1.2, 1.84666),  # 1
        (-58.898, 0.1, None),
        (40.369, 2.8, 1.618),
        (-53.821, d4, None),
        (-17.75, 1.2, 1.804),  # 5
        (10.593, 2.99, 1.78472),
        (42.692, d7, None),
        (10.938, 1.2, 1.84666),
        (7.588, 3.8, 1.6097),
        (-246.158, 0.2, None),  # 10
        (55.976, 2.27, 1.51633),
        (-22.315, d12, None),
        (-72.551, 2.6, 1.68893),
        (-21.066, 3.05, None),
        (-9.828, 1.4, 1.72916),  # 15
        (477.075, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7164540B2/table-6")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
