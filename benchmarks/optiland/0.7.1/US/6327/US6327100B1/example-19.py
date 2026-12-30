"""Zoom lens, 8 elements, 38 to 104.035 mm, f/6.75 to 15.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d15
    1: (2.0, 0.63101, 7.83743, 8.003675),
    2: (3.43786, 1.96829, 3.43691, 30.279406),
    3: (6.16123, 0.7, 1.55072, 51.792195),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.303e-06, -1.4892e-06, 8.6811e-08, -1.1354e-09),
    9: (0.0, 0.00015717, 4.3159e-06, -8.1577e-07, 2.4927e-08),
    10: (0.0, 4.1125e-05, 1.801e-06, -4.585e-08, 2.1417e-09),
    14: (0.0, 8.8083e-05, 5.1072e-07, -3.1372e-09, 2.605e-11),
}  # fmt: skip


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (7.9613, 2.75, 1.48749),  # 1
        (-42.4257, 1.0, 1.788),
        (22.6076, d3, None),
        (-9.1654, 1.2378, 1.80518),
        (-9.7747, 0.6128, None),  # 5
        (INF, d6, None),
        (11.7299, 0.55, 1.7725),
        (6.6769, 2.9797, 1.53996),
        (530.414, d9, None),
        (-7.9278, 1.1, 1.788),  # 10
        (-28.7936, 0.1, None),
        (-32.679, 2.54, 1.72151),
        (-13.8121, 1.3496, None),
        (-10.7456, 1.1, 1.72916),
        (-19.0477, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-19")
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
