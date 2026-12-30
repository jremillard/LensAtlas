"""Zoom lens, 14 elements, 55 to 82.5 mm, f/2.5 to 3.02. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d26
    1: (3.0, 23.6, 7.68143),
    2: (19.614, 10.173, 7.680838),
    3: (33.855, 2.5, 7.680662),
}


def rows(d6, d12, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (163.467, 4.0, 1.618),  # 1
        (41.485, 12.992, None),
        (47.235, 7.0, 1.7552),
        (63.469, 5.5, None),
        (758.369, 3.0, 1.618),  # 5
        (150.096, d6, None),
        (70.851, 5.0, 1.618),
        (-298.018, 0.5, None),
        (86.403, 3.0, 1.84666),
        (42.033, 2.0, None),  # 10
        (48.512, 7.0, 1.618),
        (-197.716, d12, None),
        (35.555, 8.0, 1.80741),
        (126.223, 3.0, 1.8042),
        (30.845, 12.0, None),  # 15
        (-77.498, 4.0, 1.721),
        (59.063, 10.0, None),
        (1235.208, 4.0, 1.80518),
        (93.25, 12.0, 1.6968),
        (-72.649, 0.5, None),  # 20
        (87.408, 12.0, 1.618),
        (-319.52, 1.0, None),
        (134.98, 7.0, 1.618),
        (-2269.684, 5.0, None),
        (INF, 40.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-17")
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
