"""Zoom lens, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d18, d22
    1: (0.17, 2.46, 0.72, 0.17, 0.8227982),
    2: (1.59, 1.04, 0.34, 0.55, 0.8148984),
    3: (2.53, 0.1, 0.72, 0.17, 0.8361933),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.36277, 0.0170026, 0.000508443, 0.0),
    17: (-0.00202067, -0.0369901, 0.0118705, 0.0),
    18: (-18.4083, 0.0152775, 0.0253454, 0.0),
    20: (-41.1618, 0.302257, -0.340681, 0.161989),
}  # fmt: skip


def rows(d6, d11, d14, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (16.869, 0.17, 1.846659),  # 1
        (4.043, 0.04, None),
        (4.223, 0.91, 1.696797),
        (-13.739, 0.04, None),
        (3.05, 0.54, 1.804),  # 5
        (8.666, d6, None),
        (7.481, 0.12, 1.882997),
        (0.965, 0.48, None),
        (-1.187, 0.12, 1.603112),
        (1.528, 0.42, 1.846659),  # 10
        (-34.635, d11, None),
        (1.43, 0.54, 1.583126),
        (14.198, 0.17, None),
        (INF, d14, None),
        (1.662, 0.12, 1.922862),  # 15
        (0.954, 0.0, None),
        (0.95, 0.76, 1.6691),
        (-3.568, d18, None),
        (-10.33, 0.12, 1.6691),
        (2.322, 0.18, None),  # 20
        (INF, 0.85, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5818646A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
