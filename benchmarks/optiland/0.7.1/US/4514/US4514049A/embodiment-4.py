"""Zoom lens for a copying machine, 6 elements, 322.49 to 342.08 mm, f/11.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d6, d7, d9, d13
    1: (8.437, 8.863, 8.863, 8.437, 743.0692),
    2: (6.92, 10.38, 10.38, 6.92, 625.7714),
    3: (7.393, 9.907, 9.907, 7.393, 559.7628),
    4: (9.911, 7.389, 7.389, 9.911, 462.7444),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (115.134, 22.723, 1.65844),  # 1
        (184.173, 11.427, None),
        (-147.958, 5.054, 1.61659),
        (213.061, d4, None),
        (-1191.611, 8.65, 1.744),  # 5
        (-116.524, d6, None),
        (INF, d7, None),
        (116.524, 8.65, 1.744),
        (1191.611, d9, None),
        (-213.061, 5.054, 1.61659),  # 10
        (147.958, 11.427, None),
        (-184.173, 22.723, 1.65844),
        (-115.134, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4514049A/embodiment-4")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
