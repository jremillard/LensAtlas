"""Zoom lens, 12 elements, 22.6 to 78 mm, f/4.1 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d23
    1: (1.845, 9.776, 5.3, 31.742718),
    2: (14.063, 3.945, 1.56, 51.412511),
    3: (23.329, 2.0, 1.0, 58.999688),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -7.0354e-05, -2.3711e-07, -2.7543e-10, -1.3964e-11, 2.1543e-15),
}  # fmt: skip


def rows(d5, d13, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (99.57, 1.3, 1.8335),  # 1
        (51.213, 6.55, 1.58913),
        (-231.256, 0.1, None),
        (29.771, 4.25, 1.713),
        (41.486, d5, None),  # 5
        (48.547, 1.1, 1.8042),
        (10.166, 4.4, None),
        (-29.871, 1.0, 1.7545),
        (20.567, 0.3, None),
        (17.091, 3.7, 1.75),  # 10
        (-35.212, 0.95, None),
        (-15.461, 1.3, 1.6968),
        (-45.12, d13, None),
        (INF, 0.5, None),
        (24.012, 3.3, 1.62041),  # 15
        (-27.706, 0.1, None),
        (25.738, 4.72, 1.51742),
        (-12.417, 1.36, 1.80741),
        (103.642, d19, None),
        (40.082, 4.8, 1.51823),  # 20
        (-17.548, 1.47, None),
        (-98.721, 1.45, 1.805),
        (40.242, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815321A/embodiment-7")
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
