"""Wide and fast zoom lens for an electronic camera, 7-21 mm, f/2, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.35  # no value depends on it

POSITIONS = {  # d7, d12, d16, d19, d21, d28
    1: (38.23696, 2.1, 13.42309, 3.0, 2.4, 0.0002157256),
    2: (9.9572, 7.45005, 8.07305, 2.83043, 7.9196, 0.0003046066),
    3: (2.0, 13.52309, 2.0, 3.10552, 13.71758, 0.0005025113),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 2.0897e-05, -3.4398e-08, 0.0),
    11: (0.0, -3.6082e-05, -1.0082e-07, 7.8344e-10),
    20: (0.0, 3.7594e-06, -3.851e-11, 6.7843e-10),
}  # fmt: skip


def rows(d7, d12, d16, d19, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (85.8891, 7.5, 1.6968),  # 1
        (3494.1823, 0.2, None),
        (39.6809, 1.5, 1.7725),
        (15.6987, 11.0, None),
        (-28.8752, 1.5, 1.56384),  # 5
        (33.9701, 5.0, 1.84666),
        (55.2665, d7, None),
        (-27.5606, 0.9, 1.7859),
        (20.316, 4.0, 1.6228),
        (-30.0983, 0.2, None),  # 10
        (20.352, 3.5, 1.61772),
        (-30.0124, d12, None),
        (INF, 2.7647, None),
        (-26.1295, 2.5, 1.801),
        (-13.1776, 1.0, 1.51823),  # 15
        (23.2662, d16, None),
        (33.2133, 1.2, 1.84666),
        (12.8863, 5.0, 1.618),
        (-53.3193, d19, None),
        (30.7837, 4.5, 1.6935),  # 20
        (-107.8863, d21, None),
        (INF, 17.0, 1.51633),
        (INF, 1.0, None),
        (INF, 1.6, 1.54771),
        (INF, 1.0, None),  # 25
        (INF, 0.75, 1.52249),
        (INF, 1.3402, None),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6967782B2/example-2")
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
out["image"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
