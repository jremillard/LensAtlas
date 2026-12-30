"""Zoom lens, 10 elements, 28.789 to 80.168 mm, f/3.56 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17, d21
    1: (18.7085, 8.5816, 12.553417),
    2: (9.2052, 6.1733, 24.802702),
    3: (1.2735, 4.7419, 49.056774),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.3152e-05, -7.6064e-08, 2.0703e-10, -1.9637e-12),
}  # fmt: skip


def rows(d4, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-79.047, 1.4009, 1.79668),  # 1
        (16.1826, 3.1838, None),
        (23.6971, 3.8206, 1.79504),
        (116.6604, d4, None),
        (21.6995, 3.5659, 1.48749),  # 5
        (-66.219, 0.8915, None),
        (INF, 1.9103, None),
        (16.9119, 2.5471, 1.5168),
        (943.2956, 0.6368, None),
        (-59.0272, 1.0188, 1.80454),  # 10
        (10.9709, 3.6933, 1.58913),
        (-148.6528, 0.6368, None),
        (41.8197, 2.0377, 1.7481),
        (-278.5042, 0.6368, None),
        (INF, 3.6837, None),  # 15
        (263.8029, 1.2735, 1.79631),
        (29.6423, d17, None),
        (115.5738, 3.0729, 1.71736),
        (-35.9756, 3.5734, None),
        (-13.3328, 1.2735, 1.6968),  # 20
        (-49.0703, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5867325A/embodiment-16")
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
