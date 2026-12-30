"""Zoom lens, 10 elements, 8.1 to 28.75 mm, f/2.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d17, d21
    1: (2.0, 19.64, 2.83, 1.987986),
    2: (8.49, 6.47, 10.23, 1.976468),
    3: (9.92, 1.55, 18.02, 1.951627),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -0.00052491, -8.7439e-06, -4.0277e-08),
    18: (0.0, 5.9492e-05, -2.9752e-07, 7.1328e-09),
}  # fmt: skip


def rows(d2, d8, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (40.606, 3.49, 1.48749),  # 1
        (-60.411, d2, None),
        (-52.275, 1.0, 1.83481),
        (11.056, 2.23, None),
        (-25.361, 1.0, 1.83481),  # 5
        (72.689, 2.78, None),
        (34.413, 2.04, 1.80518),
        (-44.443, d8, None),
        (INF, 0.93, None),
        (14.353, 2.05, 1.6968),  # 10
        (-122.498, 0.1, None),
        (10.626, 2.7, 1.60311),
        (-43.93, 3.55, 1.80518),
        (11.568, 2.97, None),
        (13.464, 2.05, 1.58913),  # 15
        (-414.0, 1.0, 1.61772),
        (8.834, d17, None),
        (20.393, 2.4, 1.58913),
        (-36.803, 1.81, None),
        (INF, 2.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580565B2/embodiment-3")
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
