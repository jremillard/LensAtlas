"""Zoom lens, 12 elements, 6.55 to 61 mm, f/3.9 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21, d24, d28
    1: (0.7469, 17.63827, 1.99764, 7.68233, 2.87011, 2.042013),
    2: (12.21974, 6.16543, 0.85035, 2.90191, 8.79782, 2.042136),
    3: (15.17127, 3.2139, 0.5552, 10.59213, 1.40275, 2.042369),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.5, 3.6411e-06, 0.0),
    7: (-1.8224, 0.0021465, -2.5577e-05),
    13: (-0.6927, -0.00013376, 0.0),
    20: (-0.5599, 0.0, 0.0),
    24: (-100.0, -0.0003158, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (25.955, 1.4, 1.92286),  # 1
        (20.81, 5.9, 1.4565),
        (222.0859, 0.1, None),
        (17.1799, 5.3, 1.45457),
        (331.1581, d5, None),  # 5
        (-55.2024, 1.0, 1.85135),
        (4.0941, 2.5, None),
        (-52.5834, 1.0, 1.883),
        (36.3122, 0.1, None),
        (10.8248, 1.5, 1.94595),  # 10
        (42.0827, d11, None),
        (INF, 0.3, None),
        (5.359, 2.1, 1.51428),
        (-18.4083, 0.9, None),
        (-105.1597, 1.0, 1.83481),  # 15
        (6.1759, 0.5, None),
        (14.0411, 1.8, 1.456),
        (-12.8987, 0.0, None),
        (INF, d19, None),
        (7.6567, 1.0, 1.49782),  # 20
        (7.8294, d21, None),
        (9.4449, 1.0, 2.00069),
        (6.5133, 2.6, 1.45559),
        (-46.4002, d24, None),
        (INF, 0.9, 1.54437),  # 25
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8040615B2/example-8")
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
