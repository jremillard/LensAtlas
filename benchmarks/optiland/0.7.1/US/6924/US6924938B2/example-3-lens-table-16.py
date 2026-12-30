"""Zoom lens, 12 elements, 7.4 to 71.774 mm, f/3.2 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d11, d14, d19, d21, d25
    1: (0.804, 22.644, 13.349, 2.851, 2.407, 4.649391),
    2: (14.741, 8.687, 7.688, 6.276, 2.998, 6.31182),
    3: (22.227, 1.221, 1.0, 19.327, 1.7, 1.2405),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.147, -1.17e-06, -1.81e-09, -1.63e-12, -4e-15),
    6: (329.27, 2.54e-05, -1.79e-07, 2.11e-09, -9.67e-12),
    13: (-2.312, 0.000103, -4.38e-07, -8.49e-10, -6.16e-14),
    15: (-0.886, -4.16e-05, 5.05e-08, 2.28e-09, -3.7e-11),
    20: (-0.37, -2.44e-06, -3.88e-07, 7.45e-08, -1.57e-09),
}  # fmt: skip


def rows(d5, d11, d14, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (102.324, 1.2, 1.81),  # 1
        (28.72, 4.34, 1.62),
        (316.9, 0.1, None),
        (26.521, 4.556, 1.616),
        (-1623.049, d5, None),  # 5
        (-233.391, 1.0, 1.843),
        (11.103, 3.185, None),
        (-64.989, 0.8, 1.587),
        (11.604, 2.933, 1.847),
        (-33.164, 0.8, 1.835),  # 10
        (34.007, d11, None),
        (INF, 1.0, None),
        (11.848, 1.313, 1.487),
        (20.383, d14, None),
        (14.12268, 2.488, 1.506),  # 15
        (-24.665, 0.1, None),
        (13.579, 3.222, 1.693),
        (-18.727, 3.5, 1.783),
        (7.417, d19, None),
        (13.963, 1.565, 1.487),  # 20
        (110.201, d21, None),
        (INF, 0.927, 1.549),
        (INF, 0.8, None),
        (INF, 0.5, 1.5),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924938B2/example-3-lens-table-16")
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
