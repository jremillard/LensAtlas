"""Zoom lens, 9 elements, 36.5 to 101.999 mm, f/2.92 to 5.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (28.514, 7.253978),
    2: (11.517, 17.18914),
    3: (0.646, 34.94765),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.071674, 3.221728e-07, 4.065251e-09, -1.096925e-11, 1.113897e-14),
    9: (-0.640719, -1.052945e-05, -4.057532e-08, 9.494987e-11, -9.978813e-13),
    15: (-0.241523, -2.499751e-06, 1.21563e-07, -1.683378e-09, 3.317575e-12),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-77.786, 0.945, 1.834),  # 1
        (29.381, 1.237, None),
        (33.157, 3.954, 1.84666),
        (229.379, d4, None),
        (19.893, 5.372, 1.59181),  # 5
        (-46.078, 0.8, 1.835),
        (-211.03, 0.8, None),
        (INF, 0.8, None),
        (23.248, 3.218, 1.48749),
        (-128.429, 1.178, None),  # 10
        (-60.671, 1.095, 1.834),
        (14.567, 0.101, None),
        (14.697, 8.586, 1.5213),
        (-34.238, 22.249, None),
        (-13.852, 0.791, 1.603),  # 15
        (135.446, 3.44, 1.84666),
        (-77.71, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-5")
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
