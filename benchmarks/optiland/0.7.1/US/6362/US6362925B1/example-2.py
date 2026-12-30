"""Zoom lens, 3 elements, 4 to 12 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.2  # no value depends on it

POSITIONS = {  # d2, d4, d5, d7
    1: (1.0, 20.7976, 1.0, 6.032567),
    2: (10.683, 11.1147, 0.8069, 6.231833),
    3: (19.3976, 2.4, 0.7706, 6.278498),
}

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, -0.0013357, -7.1453e-06),
    7: (0.0, 0.00097405, -3.6001e-05),
}  # fmt: skip


def rows(d2, d4, d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (27.7492, 3.0, 1.51633),  # 1
        (-359.6369, d2, None),
        (48.8774, 0.8, 1.51633),
        (6.8, d4, None),
        (INF, d5, None),  # 5
        (6.7162, 4.432, 1.52542),
        (-5.3034, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6362925B1/example-2")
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
print(json.dumps(out))
