"""Zoom lens, 7 elements, 39.343 to 73.324 mm, f/3.997 to 7.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.289, 7.814),
    2: (7.086, 22.275),
    3: (2.575, 41.875),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 1.3412e-05, -2.083e-08, 9.5091e-10),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (19.4615, 3.0, 1.61272),  # 1
        (135.6113, 1.4303, None),
        (-19.183, 2.2, 1.834),
        (46.1096, 1.0, None),
        (-230.8738, 4.5068, 1.49831),  # 5
        (-14.9166, 0.15, None),
        (35.9315, 2.7, 1.54072),
        (-39.9827, 1.5999, None),
        (INF, d9, None),
        (-60.7536, 3.0, 1.5005),  # 10
        (-21.3976, 0.2, None),
        (-46.4027, 1.35, 1.5005),
        (188.2538, 5.6966, None),
        (-12.8386, 1.6, 1.691),
        (-38.7289, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5109299A/embodiment-5")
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
