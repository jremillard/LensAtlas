"""Zoom lens, 15 elements, 28.7 to 83 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d7, d13, d18, d24
    1: (57.136, 3.0, 9.5, 37.676515),
    2: (20.802, 6.221, 6.56, 48.774785),
    3: (1.0, 11.479, 1.5, 62.671533),
}


def rows(d7, d13, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (1113.671, 4.0, 1.5168),  # 1
        (-256.95, 0.15, None),
        (254.511, 2.5, 1.8075),
        (31.529, 9.2, None),
        (-402.311, 2.1, 1.5168),  # 5
        (34.81, 6.0, 1.80518),
        (105.93, d7, None),
        (86.466, 1.5, 1.75),
        (33.407, 6.5, 1.7725),
        (-41.419, 1.5, 1.80518),  # 10
        (-76.708, 0.15, None),
        (26.69, 4.0, 1.67),
        (74.115, d13, None),
        (408.916, 3.0, 1.80518),
        (-43.388, 1.2, 1.6968),  # 15
        (46.721, 1.797, None),
        (-70.031, 1.3, 1.60311),
        (95.768, d18, None),
        (189.882, 1.2, 1.8075),
        (17.866, 4.3, 1.60311),  # 20
        (-38.98, 0.14, None),
        (249.057, 6.0, 1.67),
        (-16.731, 1.5, 1.7425),
        (-294.053, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4516839A/example-4")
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
print(json.dumps(out))
