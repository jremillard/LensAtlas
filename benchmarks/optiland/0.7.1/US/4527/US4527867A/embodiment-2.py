"""Zoom lens, 15 elements, 28.8 to 97 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d7, d14, d19, d24, d26
    1: (33.439, 3.461, 15.078, 1.298, 45.12508),
    2: (12.311, 13.834, 9.892, 6.484, 45.12745),
    3: (0.94, 28.454, 2.582, 13.794, 45.13408),
}


def rows(d7, d14, d19, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (149.185, 3.7, 1.65844),  # 1
        (-791.524, 0.1, None),
        (111.059, 2.0, 1.713),
        (35.479, 6.6, None),
        (-278.744, 3.5, 1.84666),  # 5
        (-62.614, 1.7, 1.755),
        (63.443, d7, None),
        (88.653, 4.0, 1.755),
        (-57.429, 1.1, 1.84666),
        (369.859, 0.1, None),  # 10
        (64.117, 3.8, 1.5168),
        (-66.924, 0.1, None),
        (29.292, 3.1, 1.58913),
        (86.013, d14, None),
        (-787.6826, 1.0, 1.5168),  # 15
        (85.17, 1.9, None),
        (-35.626, 1.0, 1.6968),
        (19.359, 2.0, 1.80518),
        (41.92, d19, None),
        (249.057, 3.9, 1.744),  # 20
        (-33.688, 0.1, None),
        (93.889, 8.0, 1.58904),
        (-22.526, 1.1, 1.80518),
        (-312.252, d24, None),
        (-811.278, 2.5, 1.68893),  # 25
        (-100.888, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4527867A/embodiment-2")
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
