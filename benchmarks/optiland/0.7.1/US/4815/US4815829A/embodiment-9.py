"""Zoom lens, 12 elements, 72.45 to 192 mm, f/3.76 to 4.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d22
    1: (1.86, 18.52, 44.558303),
    2: (25.26, 10.42, 54.779356),
    3: (37.66, 1.93, 74.144787),
}


def rows(d3, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (90.573, 2.8, 1.76182),  # 1
        (46.113, 11.5, 1.62012),
        (-264.521, d3, None),
        (-180.985, 1.95, 1.804),
        (98.545, 3.44, None),  # 5
        (-57.704, 1.7, 1.713),
        (52.984, 1.443, None),
        (51.427, 5.0, 1.80518),
        (-92.833, 1.35, None),
        (-74.014, 2.0, 1.7725),  # 10
        (141.342, d11, None),
        (167.159, 4.0, 1.72916),
        (-77.137, 0.1, None),
        (50.945, 7.6, 1.52542),
        (-55.047, 1.9, 1.7847),  # 15
        (144.787, 0.3, None),
        (38.188, 5.2, 1.51821),
        (196.731, 29.41, None),
        (73.671, 7.0, 1.5927),
        (-134.754, 5.09, None),  # 20
        (-25.945, 1.7, 1.7725),
        (-78.115, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815829A/embodiment-9")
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
