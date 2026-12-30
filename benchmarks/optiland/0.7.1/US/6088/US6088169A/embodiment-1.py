"""Zoom lens, 5 elements, 2.808 to 5.377 mm, f/2.81 to 5.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

POSITIONS = {  # d2, d4, d6, d11
    1: (10.0068, 1.05, 1.275, 0.252859),
    2: (7.4139, 2.3205, 2.5974, 0.252833),
    3: (5.4033, 1.9779, 4.9506, 0.253217),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.906725, 0.0033203, 0.00035547, 1.1938e-08, 1.2e-13),
    4: (-6.91576, -0.00039728, 0.00011265, 1.8674e-08, 2.4461e-14),
    6: (-18.81706, 0.0076123, 1.516e-05, -3.2824e-07, -1.553e-10),
}  # fmt: skip


def rows(d2, d4, d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (13.361, 1.1, 1.49023),  # 1
        (2.2525, d2, None),
        (5.0223, 2.25, 1.49023),
        (-36.6484, d4, None),
        (4.7555, 1.65, 1.49023),  # 5
        (8.9267, d6, None),
        (15.9766, 3.0, 1.7725),
        (-3.0277, 1.0, 1.84666),
        (-22.9313, 2.0, None),
        (INF, 0.55, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6088169A/embodiment-1")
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
