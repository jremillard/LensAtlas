"""Zoom lens, 8 elements, 39.03 to 135 mm, f/4.7 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (2.5, 13.95, 9.88),
    2: (9.4, 7.41, 29.7),
    3: (17.45, 2.3, 66.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.7364e-05, -2.8134e-08, 0.0),
    12: (0.0, 8.5525e-05, -2.0968e-07, 7.0435e-09),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-35.1, 1.5, 1.84666),  # 1
        (-50.992, 0.1, None),
        (33.209, 3.35, 1.48749),
        (-71.4, d4, None),
        (-20.138, 1.5, 1.883),  # 5
        (20.138, 3.06, 1.71736),
        (-62.447, 3.07, None),
        (18.66, 2.62, 1.84666),
        (13.34, 3.71, 1.58636),
        (-19.635, 1.3, None),  # 10
        (INF, d11, None),
        (-114.387, 2.6, 1.58547),
        (-32.055, 3.65, None),
        (-10.45, 1.5, 1.72916),
        (-146.467, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969880A/example-1")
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
