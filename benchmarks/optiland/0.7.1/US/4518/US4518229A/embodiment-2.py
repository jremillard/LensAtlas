"""Telephoto lens, 10 elements, 351.85 to 390 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d10, d15, d18
    1: (5.023, 16.119, 157.1549),
    2: (16.154, 4.988, 157.1541),
}


def rows(d10, d15, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (184.455, 15.001, 1.4952),  # 1
        (-393.218, 0.54, None),
        (163.41, 15.0, 1.4952),
        (-1234.902, 3.0, None),
        (-489.893, 4.0, 1.721),  # 5
        (345.051, 89.721, None),
        (-104.848, 2.0, 1.6935),
        (-179.807, 2.051, None),
        (968.373, 5.0, 1.5168),
        (-138.949, d10, None),  # 10
        (-1249.828, 6.5, 1.70055),
        (-71.112, 1.5, 1.62041),
        (268.642, 4.0, None),
        (-309.437, 2.0, 1.5725),
        (90.779, d15, None),  # 15
        (2039.775, 2.0, 1.6727),
        (98.535, 6.5, 1.60311),
        (-115.864, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4518229A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
print(json.dumps(out))
