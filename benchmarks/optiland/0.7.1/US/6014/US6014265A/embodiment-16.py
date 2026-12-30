"""Zoom lens, 6 elements, 39.14 to 116.4 mm, f/4.64 to 10.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (2.0, 2.877, 15.646, 9.708),
    2: (4.347, 7.032, 7.324, 32.037),
    3: (8.685, 9.529, 2.0, 70.143),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.5472, 6.8034e-05, 2.2151e-07, 1.8928e-09, 4.3557e-11),
    12: (-1.1762, 1.6846e-05, 4.7752e-08, -5.6211e-10, 4.633e-13),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-44.9276, 1.8, 1.78472),  # 1
        (2003.3044, 0.15, None),
        (22.679, 2.3, 1.51823),
        (117.8594, d4, None),
        (26.2458, 2.1, 1.6727),  # 5
        (140.9926, 0.9, None),
        (INF, d7, None),
        (-16.0819, 1.6, 1.78472),
        (-24.1717, 3.5273, None),
        (151.7049, 3.8, 1.52542),  # 10
        (-17.7563, d11, None),
        (-14.978, 1.9, 1.52542),
        (109.9367, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014265A/embodiment-16")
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
