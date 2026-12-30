"""Eyepiece, 2 elements, 57.711 to 59.633 mm. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4
    1: (1.4, 2.2),
    2: (1.0, 1.4),
    3: (0.4, 0.2),
}


def rows(d2, d4):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (140.0, 79.65, 1.51633),  # 1
        (INF, d2, None),
        (32.827, 1.5, 1.72825),
        (18.512, d4, None),
        (18.827, 5.0, 1.62041),  # 5
        (-2466.124, 0.0, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4437750A/embodiment-1")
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
out["dioptre_1"] = None  # this program cannot calculate it
out["finder_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["finder_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
out["finder_3"] = None  # this program cannot calculate it
print(json.dumps(out))
