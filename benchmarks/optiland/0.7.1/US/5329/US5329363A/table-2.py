"""Projection lens for a television tube, 67.1 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (687.2311, 23.88),
    2: (772.4752, 23.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.2298e-06, -9.9587e-10, 8.9925e-14, 8.8128e-17, 1.5957e-20, -6.2014e-24),
    2: (0.0, -1.005e-06, 5.4724e-10, -1.0328e-13, 1.0912e-15, -7.8095e-19, 1.7139e-22),
    3: (0.0, 1.2975e-06, 4.6849e-10, -6.8257e-14, -3.0102e-17, -6.0051e-22, -2.9973e-24),
    4: (0.0, 3.9001e-07, -7.5235e-10, 1.1379e-13, 1.9801e-17, 1.1792e-20, -5.4463e-24),
    8: (0.0, 2.0724e-06, 1.0003e-09, -1.2379e-12, 3.7628e-16, 6.9378e-19, -4.9507e-22),
    9: (0.0, 2.5733e-06, -5.7329e-10, 2.1886e-13, -6.1474e-16, -7.3049e-19, 4.8423e-22),
    11: (0.0, -6.0886e-07, -3.2887e-09, 1.0661e-11, -1.6754e-14, -1.0759e-17, -2.0292e-21),
    12: (0.0, -1.3415e-07, 2.2549e-09, -5.1248e-12, 9.4682e-15, -8.6153e-18, 3.7008e-21),
    13: (0.0, -9.9693e-06, 2.3092e-08, -4.332e-11, 3.7847e-14, -1.2863e-17, -8.4506e-22),
}  # fmt: skip


def rows(d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (77.244, 8.0, 1.59495),  # 1
        (141.1455, 8.5449, None),
        (-137.4052, 10.0, 1.49354),
        (-117.3871, -3.3, None),
        (INF, 3.8, None),  # 5
        (69.0, 20.0, 1.64129),
        (-166.7425, 0.5, None),
        (-157.4535, 6.0, 1.49354),
        (-264.4856, 2.06896, None),
        (INF, 4.0, None),  # 10
        (-271.4059, 7.0, 1.49354),
        (-86.5622, d12, None),
        (-41.2206, 4.0, 1.49354),
        (-38.7, 9.0, 1.433),
        (INF, 13.1, 1.566),  # 15
        (-350.0, 0.00089, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329363A/table-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
