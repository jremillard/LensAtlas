"""Zoom lens, 12 elements, 28.98 to 145.26 mm, f/4.3 to 7.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24
    1: (0.9, 18.887, 9.645, 38.917841),
    2: (15.936, 8.656, 4.176, 58.655908),
    3: (30.326, 0.737, 1.516, 77.300432),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -3.1468e-05, -5.8852e-08, -4.4515e-11, -2.0747e-13),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (148.634, 2.7, 1.80518),  # 1
        (54.752, 6.65, 1.48749),
        (-261.516, 0.2, None),
        (40.877, 5.0, 1.65844),
        (141.604, d5, None),  # 5
        (107.49, 1.5, 1.7725),
        (14.845, 4.5, None),
        (-43.168, 1.4, 1.72916),
        (39.431, 0.2, None),
        (27.458, 3.45, 1.84666),  # 10
        (-82.928, 0.9, None),
        (-29.851, 1.45, 1.7725),
        (-126.325, d13, None),
        (INF, 1.0, None),
        (37.913, 2.8, 1.48749),  # 15
        (-49.81, 0.2, None),
        (27.987, 2.8, 1.48749),
        (-339.01, 1.728, None),
        (-36.89, 1.54, 1.80809),
        (-325.148, d20, None),  # 20
        (36.67, 5.0, 1.51633),
        (-37.908, 6.622, None),
        (-222.149, 1.7, 1.75512),
        (59.83, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433938B1/embodiment-10")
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
