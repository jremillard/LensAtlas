"""Zoom lens, 15 elements, 29 to 101.5 mm, f/4.1 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d22, d28
    1: (1.8, 20.13, 14.01, 39.000919),
    2: (15.36, 8.98, 10.76, 55.171689),
    3: (29.97, 1.29, 9.85, 71.273238),
}


def rows(d5, d13, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (141.446, 1.8, 1.84666),  # 1
        (65.548, 8.0, 1.603112),
        (-1920.275, 0.15, None),
        (41.278, 5.0, 1.733997),
        (69.266, d5, None),  # 5
        (26.753, 1.2, 1.834807),
        (12.779, 6.97, None),
        (-111.739, 1.0, 1.804),
        (27.679, 0.2, None),
        (20.183, 4.2, 1.84666),  # 10
        (-229.709, 1.2, None),
        (-34.939, 1.0, 1.804),
        (343.16, d13, None),
        (INF, 1.0, None),
        (382.311, 0.9, 1.805181),  # 15
        (13.917, 3.2, 1.6393),
        (-70.454, 0.2, None),
        (26.018, 2.5, 1.72),
        (-51.1, 1.5, None),
        (-45.633, 2.4, 1.84666),  # 20
        (-15.099, 0.9, 1.749497),
        (225.399, d22, None),
        (-25.512, 3.0, 1.48749),
        (-17.904, 0.2, None),
        (65.171, 4.0, 1.48749),  # 25
        (-43.8, 3.14, None),
        (-18.241, 1.4, 1.84666),
        (-31.177, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6462885B2/embodiment-3")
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
