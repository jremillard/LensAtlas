"""Zoom projection lens, 13 elements, 29 to 40 mm, f/1.78 to 1.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d12, d17, d26
    1: (6.021, 6.814, 11.633, 4.783, 6.999394),
    2: (9.871, 3.023, 7.259, 9.098, 6.999714),
    3: (16.591, 0.3, 0.3, 12.06, 6.999799),
}


def rows(d4, d8, d12, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (158.364, 2.5, 1.62041),  # 1
        (41.832, 10.607, None),
        (-148.587, 2.5, 1.5168),
        (73.506, d4, None),
        (-698.134, 5.245, 1.744),  # 5
        (-78.884, 18.529, None),
        (59.455, 7.165, 1.62041),
        (-118.368, d8, None),
        (112.292, 2.5, 1.7552),
        (33.992, 5.22, 1.62041),  # 10
        (875.457, 2.153, None),
        (INF, d12, None),
        (25.38, 4.561, 1.7552),
        (101.238, 2.5, 1.6172),
        (21.661, 7.303, None),  # 15
        (-53.191, 2.5, 1.7552),
        (45.406, d17, None),
        (-165.703, 2.5, 1.7552),
        (46.375, 8.0, 1.62041),
        (-48.735, 0.3, None),  # 20
        (106.483, 6.188, 1.62041),
        (-70.311, 0.3, None),
        (39.003, 6.177, 1.62041),
        (235.777, 2.0, None),
        (INF, 27.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515803B2/example-2")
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
