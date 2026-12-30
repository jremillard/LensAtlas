"""Zoom lens, 6 elements, 1 to 2.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.437, 0.619, 0.149),
    2: (0.144, 2.372, 0.149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0003356, -0.04004, 0.1599, -0.2456, 0.1704),
    2: (-0.6902, -0.1829, 0.5102, -1.739, 1.847),
    6: (-0.001792, 0.005774, 1.035, -1.521, 19.17),
    7: (-0.0001476, 0.8746, 1.223, 7.38, 46.14),
    11: (0.0001267, 0.1131, -0.6876, 1.868, -1.156),
    12: (-8.2e-06, 0.4163, -2.107, 5.005, -3.545),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-2.7565, 0.1282, 1.5084),  # 1
        (0.5757, 0.1907, None),
        (1.103, 0.2202, 1.845),
        (2.9951, d4, None),
        (INF, 0.0233, None),  # 5
        (0.7096, 0.4623, 1.5084),
        (-2.425, 0.0282, None),
        (4.396, 0.3374, 1.8448),
        (-0.8838, 0.258, 1.7218),
        (0.7459, d10, None),  # 10
        (1.7696, 0.3884, 1.5084),
        (-2.1526, 0.2051, None),
        (INF, 0.1026, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7006300B2/embodiment-4")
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
