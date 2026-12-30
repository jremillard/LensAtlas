"""Viewfinder eyepiece for a single-lens reflex camera, 59.8 to 61.4 mm, 3 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d11
    1: (2.5, 9.5, 18.1),
    2: (4.7, 7.3, 20.0),
    3: (7.4, 4.6, 22.5),
}


def rows(d7, d9, d11):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 1.2, 1.49108),  # 1
        (INF, 2.25, None),
        (INF, 86.518, 1.5168),
        (INF, 0.5, None),
        (21.136, 7.1, 1.713),  # 5
        (96.945, 8.0, 1.69895),
        (13.33, d7, None),
        (21.554, 5.2, 1.7725),
        (83.401, d9, None),
        (INF, 1.0, 1.52216),  # 10
        (INF, d11, None),
        (INF, 0.0, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6424468B1/embodiment-7")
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
