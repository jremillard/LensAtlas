"""Zoom lens, 14 elements, 3.985 to 90.863 mm, f/1.65 to 3.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.2  # no value depends on it

POSITIONS = {  # d7, d14, d15, d22, d25
    1: (1.25, 57.521, 11.72, 4.841, 2.19),
    2: (34.04, 24.732, 2.013, 8.535, 8.203),
    3: (52.491, 6.28, 1.22, 8.276, 9.255),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.14751e-05, -1.70919e-07, 2.94821e-10, 0.0),
    9: (0.0, 2.16528e-05, 1.07398e-07, 1.17826e-10, -1.13279e-11),
    16: (0.0, -1.92619e-05, -5.76624e-08, 4.96538e-12, 0.0),
    17: (0.0, -9.14592e-06, 5.88703e-09, 2.43982e-10, 0.0),
    20: (0.0, -2.75891e-05, 0.0, 0.0, 0.0),
    23: (0.0, -4.89691e-06, -3.09128e-08, 1.48587e-09, -1.1117e-11),
}  # fmt: skip


def rows(d7, d14, d15, d22, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (176.9, 1.5, 1.90366),  # 1
        (57.87, 9.5, 1.497),
        (2760.0, 0.15, None),
        (64.4, 7.13, 1.59282),
        (764.0, 0.15, None),  # 5
        (66.4, 4.18, 1.8042),
        (153.0, d7, None),
        (300.0, 1.2, 1.88202),
        (11.515, 7.21, None),
        (-20.0, 0.6, 1.881),  # 10
        (-750.0, 0.5, None),
        (55.0, 3.7, 1.92286),
        (-24.0, 0.6, 1.7725),
        (-278.0, d14, None),
        (INF, d15, None),  # 15
        (15.212, 3.0, 1.68893),
        (53.844, 4.8, None),
        (49.56, 0.7, 1.92119),
        (15.53, 2.1, None),
        (21.117, 3.5, 1.4971),  # 20
        (-24.9, 0.75, 1.71736),
        (-38.24, d22, None),
        (24.524, 4.0, 1.4971),
        (-14.9, 0.6, 1.58144),
        (-36.8, d25, None),  # 25
        (INF, 2.345, 1.5168),
        (INF, 1.0, None),
        (INF, 17.2, 1.5168),
        (INF, 0.53, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9432585B2/embodiment-2")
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
