"""Zoom lens, 16 elements, 14 to 42 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d4, d10, d27
    1: (1.0813, 14.1973, 7.425226),
    2: (10.4363, 9.4436, 7.425211),
    3: (16.2275, 0.6152, 7.425189),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 6.6604e-06, -6.9316e-09),
    7: (0.0, -3.6866e-05, 1.5269e-08),
    14: (0.0, 0.00013721, 5.791e-07),
}  # fmt: skip


def rows(d4, d10, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (35.995, 7.5, 1.6516),  # 1
        (-38.08, 1.1, 1.84666),
        (-83.906, 0.21, 1.55),
        (-64.422, d4, None),
        (554.895, 0.9, 1.7725),  # 5
        (16.443, 0.15, 1.55),
        (14.022, 3.0, None),
        (-15.88, 0.9, 1.834),
        (15.133, 3.1, 1.84666),
        (-38.761, d10, None),  # 10
        (14.451, 6.3, 1.6779),
        (INF, 0.7, 1.80518),
        (23.866, 0.1, 1.55),
        (34.188, 2.1, None),
        (INF, 1.0, None),  # 15
        (19.47, 2.31, 1.7725),
        (161.22, 0.2, None),
        (12.732, 2.41, 1.7725),
        (101.08, 1.34, None),
        (23.965, 1.0, 1.80518),  # 20
        (6.322, 2.39, None),
        (66.027, 1.0, 1.834),
        (14.141, 0.42, None),
        (11.452, 2.11, 1.8061),
        (-54.035, 1.0, None),  # 25
        (INF, 5.5, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4465342A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:4], first=1))
out["fg2"] = focal_length(build(table[4:10], first=5))
out["fg3"] = focal_length(build(table[10:25], first=11))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
