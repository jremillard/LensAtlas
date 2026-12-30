"""Zoom lens, 7 elements, 39 to 135 mm, f/5.3 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (3.22, 13.01, 8.71778),
    2: (3.0, 6.17, 33.1854),
    3: (2.72, 2.04, 84.052955),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 2.451e-05, -5.42e-07, 0.0),
    4: (0.0, 2.998e-05, -5.386e-07, 0.0),
    11: (0.0, 7.348e-05, 1.225e-07, 3.939e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (20.889, 2.3, 1.48089),  # 1
        (184.972, 1.18, None),
        (-17.73, 1.5, 1.84666),
        (-70.882, d4, None),
        (-197.826, 2.62, 1.4803),  # 5
        (-15.553, 0.7, None),
        (111.299, 3.26, 1.50101),
        (-10.429, 1.1, 1.804),
        (-18.074, 1.0, None),
        (INF, d10, None),  # 10
        (-51.096, 2.53, 1.58547),
        (-26.692, 4.41, None),
        (-10.34, 1.4, 1.69),
        (-83.401, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6421186B2/embodiment-3")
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
