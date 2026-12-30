"""Zoom lens, 21 elements, 8.75 to 127 mm, f/1.72 to 2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d8, d16, d19, d39
    1: (0.6978, 39.2759, 7.5525, 1.328991),
    2: (30.2975, 5.5981, 11.6305, 1.32562),
    3: (39.7454, 3.7092, 4.0715, 1.198106),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -2.7319e-05, -1.3187e-08, -6.3498e-10),
}  # fmt: skip


def rows(d8, d16, d19, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (259.23, 1.9, 1.80518),  # 1
        (75.039, 4.14, None),
        (104.757, 9.8, 1.43875),
        (-226.292, 7.14, None),
        (69.155, 9.6, 1.59319),  # 5
        (-1405.961, 0.1, None),
        (49.204, 7.2, 1.59319),
        (146.85, d8, None),
        (219.85, 0.9, 1.90265),
        (12.126, 5.15, None),  # 10
        (-37.16, 2.3, 1.86074),
        (-20.023, 1.05, 1.7481),
        (34.027, 0.1, None),
        (27.063, 6.5, 1.6175),
        (-12.377, 1.0, 1.84042),  # 15
        (-35.592, d16, None),
        (-25.915, 0.9, 1.80411),
        (46.251, 2.45, 1.86074),
        (-218.446, d19, None),
        (-64.851, 2.65, 1.4645),  # 20
        (-30.855, 0.1, None),
        (63.447, 3.85, 1.4645),
        (-121.631, 0.1, None),
        (55.649, 7.55, 1.4645),
        (-35.301, 1.7, 1.84042),  # 25
        (-81.021, 35.65, None),
        (36.304, 6.4, 1.4645),
        (-55.538, 0.7, None),
        (-78.12, 1.5, 1.86994),
        (27.413, 7.2, 1.4645),  # 30
        (-52.585, 0.1, None),
        (204.963, 5.3, 1.51454),
        (-27.126, 1.5, 1.86994),
        (-81.659, 0.1, None),
        (29.462, 4.6, 1.4645),  # 35
        (-957.332, 10.0, None),
        (INF, 30.0, 1.60342),
        (INF, 16.2, 1.5168),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579172A/embodiment-7")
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
