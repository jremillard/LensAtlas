"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (22.944, 44.915891),
    2: (12.029, 55.761652),
    3: (4.6, 69.703574),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.02323, -3.1833e-05, 1.1552e-07, -3.8664e-09, 2.3753e-11, 0.0),
    5: (0.1687, -2.605e-05, -7.3075e-09, -2.1403e-09, 1.1257e-11, 0.0),
    7: (0.0098, 9.5703e-05, 1.1262e-07, -8.2765e-09, -3.1146e-11, -2.1e-14),
    8: (-0.05257, 0.0001553, 5.1579e-07, 1.0239e-08, -5.5151e-10, 5e-12),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (64.581, 0.955, 1.744),  # 1
        (13.551, 4.9, None),
        (28.369, 3.11, 1.5834),
        (138.287, d4, None),
        (13.535, 5.9, 1.5168),  # 5
        (-164.533, 4.4, None),
        (-51.978, 3.459, 1.84666),
        (202.885, 2.0, None),
        (43.901, 2.0, 1.5168),
        (73.585, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5446592A/embodiment-7")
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
