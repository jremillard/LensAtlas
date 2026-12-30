"""Zoom lens, 17 elements, 13 to 39 mm, f/2.79 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.65  # no value depends on it

POSITIONS = {  # d10, d13, d15, d21, d24, d31
    1: (53.87, 0.5, 0.47, 17.06, 7.29, 39.994135),
    2: (19.3, 15.3, 20.23, 12.48, 11.87, 39.999152),
    3: (7.28, 10.6, 36.95, 5.24, 19.11, 39.986305),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (3.32755, 1.67794e-06, 5.55468e-10, -1.45838e-12, 1.2629e-15, -3.79497e-19),
    14: (-0.414953, -1.25538e-06, 5.56134e-09, -5.52273e-11, 2.62913e-13, -4.61916e-16),
    15: (-0.409299, -5.64796e-07, 3.69251e-09, -3.42012e-11, 1.85309e-13, -3.60826e-16),
}  # fmt: skip


def rows(d10, d13, d15, d21, d24, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (78.308, 2.8, 1.696797),  # 1
        (27.219, 24.45, None),
        (-79.342, 1.89, 1.834807),
        (44.444, 6.23, None),
        (59.865, 5.39, 1.60342),  # 5
        (1100.405, 1.12, None),
        (223.596, 6.06, 1.670029),
        (-66.545, 0.98, None),
        (-16548.304, 1.68, 1.850259),
        (94.834, d10, None),  # 10
        (60.076, 1.5, 1.8),
        (36.337, 8.61, 1.51633),
        (-98.591, d13, None),
        (58.909, 5.63, 1.43875),
        (-76.762, d15, None),  # 15
        (INF, 2.22, None),
        (-50.435, 1.0, 1.696797),
        (24.837, 3.23, 1.805181),
        (1307.515, 1.21, None),
        (-43.003, 1.0, 1.51633),  # 20
        (73.586, d21, None),
        (138.037, 6.82, 1.43875),
        (-22.944, 0.8, 1.570989),
        (-31.987, d24, None),
        (31.163, 5.92, 1.43875),  # 25
        (-114.255, 0.47, None),
        (42.475, 0.8, 1.754998),
        (22.665, 1.5, None),
        (25.682, 8.72, 1.43875),
        (-27.612, 0.8, 1.755199),  # 30
        (-334.957, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9904044B2/embodiment-5")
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
