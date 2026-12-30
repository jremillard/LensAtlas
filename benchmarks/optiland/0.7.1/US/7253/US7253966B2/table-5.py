"""Zoom lens, 9 elements, 18.50 to 53.30 mm, f/3.4 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.93  # no value depends on it

POSITIONS = {  # d10, d19
    1: (40.91, 37.381754),
    2: (3.99, 74.091737),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -1.6052e-05, -2.7457e-08, 2.0213e-11, -3.4272e-13, 2.1019e-16),
}  # fmt: skip


def rows(d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (312.109, 3.01, 1.69895),  # 1
        (-312.109, 0.1, None),
        (64.488, 1.2, 1.8061),
        (18.496, 5.94, None),
        (62.964, 1.0, 1.6968),  # 5
        (19.094, 4.46, None),
        (31.531, 4.47, 1.69895),
        (944.83, 0.2, None),
        (94.199, 1.8, 1.52538),
        (53.793, d10, None),  # 10
        (INF, 0.6, None),
        (42.43, 2.06, 1.58913),
        (-128.075, 0.54, None),
        (21.28, 6.75, 1.51633),
        (-190.813, 1.63, None),  # 15
        (-41.497, 6.0, 1.6727),
        (18.552, 0.83, None),
        (42.12, 4.37, 1.51742),
        (-23.252, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7253966B2/table-5")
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
print(json.dumps(out))
