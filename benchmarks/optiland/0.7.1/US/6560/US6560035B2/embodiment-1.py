"""Zoom lens, 7 elements, 28.5 to 118 mm, f/5.6 to 12.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d12
    1: (2.9, 11.62, 7.99985),
    2: (2.9, 8.96, 14.296844),
    3: (0.25, 4.99, 41.272395),
    4: (0.25, 2.82, 71.794572),
    5: (0.25, 2.34, 83.193898),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 7.0277e-05, -5.1341e-08, -1.0357e-09),
    9: (0.0, 9.6011e-05, 1.092e-06, 1.044e-09),
    10: (0.0, 2.5227e-05, 1.3145e-06, 0.0),
}  # fmt: skip


def rows(d3, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-18.55, 1.2, 1.78117),  # 1
        (76.577, 1.99, 1.7856),
        (-76.577, d3, None),
        (16.66, 5.65, 1.48849),
        (-10.445, 1.5, 1.801),  # 5
        (-78.741, 0.18, None),
        (47.914, 2.8, 1.7275),
        (-17.212, d8, None),
        (-114.327, 2.69, 1.58547),
        (-27.961, 4.14, None),  # 10
        (-10.298, 1.4, 1.78685),
        (-135.093, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6560035B2/embodiment-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
