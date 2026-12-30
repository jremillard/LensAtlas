"""Zoom lens, 12 elements, 18.6 to 53 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20
    1: (25.39, 3.7, 15.4, 38.138487),
    2: (2.5, 16.9, 2.2, 60.99716),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.1101e-05, -6.1203e-08, 5.0434e-11, -5.7061e-13),
}  # fmt: skip


def rows(d7, d12, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (58.371, 1.3, 1.62299),  # 1
        (17.392, 8.63, None),
        (95.918, 1.2, 1.62299),
        (24.643, 0.15, 1.52972),
        (19.324, 2.5, None),  # 5
        (34.368, 2.79, 1.84666),
        (66.576, d7, None),
        (112.115, 2.49, 1.51742),
        (-39.999, 0.1, None),
        (20.29, 3.9, 1.48749),  # 10
        (-33.635, 1.0, 1.84666),
        (-109.808, d12, None),
        (-43.692, 2.0, 1.84666),
        (-17.366, 1.0, 1.7432),
        (39.082, d15, None),  # 15
        (128.598, 2.96, 1.60311),
        (-28.314, 0.1, None),
        (-970.537, 4.56, 1.53172),
        (-14.777, 1.0, 1.80518),
        (-34.986, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7307794B2/embodiment-6")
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
print(json.dumps(out))
