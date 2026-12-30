"""Zoom lens, 6 elements, 5.15 to 24.26 mm, f/2.88 to 6.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (15.144, 5.167, 2.35),
    2: (3.206, 16.051, 1.91),
    3: (0.636, 26.344, 1.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000219313, 7.84036e-06, -1.0337e-07, 4.61724e-10),
    2: (-0.7929, -0.000124201, 4.04837e-06, 3.69912e-07, -7.82449e-09),
    5: (-1.6504, -5.03618e-06, -1.38917e-05, -1.2562e-06, 1.41548e-07),
    6: (0.0, 0.000302132, -4.13807e-07, -5.34812e-07, 1.66857e-07),
    11: (0.0, 0.000370888, -5.15475e-05, 2.50056e-06, -4.64811e-08),
    12: (0.0, 0.000918641, -9.43428e-05, 4.38505e-06, -7.72964e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (125.792, 1.0, 1.8047),  # 1
        (5.697, 2.32, None),
        (10.104, 1.528, 1.94595),
        (18.412, d4, None),
        (6.131, 1.65, 1.4971),  # 5
        (-21.116, 0.119, None),
        (8.092, 1.969, 1.83481),
        (-5.976, 0.4, 1.6727),
        (3.617, 1.08, None),
        (INF, d10, None),  # 10
        (18.762, 1.845, 1.58313),
        (-17.649, d12, None),
        (INF, 0.8, 1.5168),
        (INF, 0.7, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8218248B2/table-2")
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
