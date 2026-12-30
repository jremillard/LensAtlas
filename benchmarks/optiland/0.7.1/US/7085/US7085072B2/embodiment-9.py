"""Zoom lens, 6 elements, 3.333 to 6.0963 mm, f/2.7978 to 3.8098. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d7, d11, d17
    1: (0.85, 5.68455, 2.66687, 0.5),
    2: (1.85271, 2.37694, 4.97177, 0.5),
    3: (0.85, 0.85, 7.50142, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00051925, -8.6387e-06, 1.9647e-07, -1.1057e-09),
    4: (0.0, 0.0013671, 8.1771e-05, -3.6217e-06, 0.0),
    7: (0.0, 0.00043065, 2.6013e-05, -2.0824e-06, 0.0),
    9: (0.0, -0.00041184, 1.1206e-05, -4.1289e-07, 0.0),
    11: (0.0, 0.0021294, 8.6703e-05, 1.0081e-05, 0.0),
    13: (0.0, -0.00062678, -3.8823e-05, 1.137e-06, 0.0),
}  # fmt: skip


def rows(d3, d7, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-9.24, 3.5, 1.8061),  # 1
        (INF, 3.5, 1.8061),
        (INF, d3, None),
        (-6.42, 0.7, 1.5481),
        (4.88, 0.66, None),  # 5
        (6.35, 3.46, 1.7552),
        (-197.62, d7, None),
        (INF, 0.0, None),
        (4.66, 5.5, 1.6204),
        (-3.8, 0.7, 1.7552),  # 10
        (-28.86, d11, None),
        (14.14, 2.31, 1.4875),
        (-18.38, 1.72, None),
        (INF, 1.44, 1.5477),
        (INF, 0.2, None),  # 15
        (INF, 0.6, 1.5163),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-9")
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
