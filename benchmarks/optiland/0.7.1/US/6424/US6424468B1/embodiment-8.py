"""Viewfinder eyepiece for a single-lens reflex camera, 67.7 to 72 mm, 3 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10
    1: (1.0, 8.3, 19.5),
    2: (2.5, 6.8, 20.8),
    3: (4.6, 4.7, 22.1),
}


def rows(d6, d8, d10):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 3.2, 1.49108),  # 1
        (-103.0, 0.75, None),
        (INF, 92.797, 1.5168),
        (INF, 0.1, None),
        (27.924, 1.0, 1.80518),  # 5
        (16.875, d6, None),
        (18.224, 3.9, 1.80411),
        (57.551, d8, None),
        (INF, 1.0, 1.52216),
        (INF, d10, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6424468B1/embodiment-8")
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
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
