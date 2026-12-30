"""Zoom lens, 8 elements, 39.14 to 104.54 mm, f/4.1 to 8.26. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d16
    1: (22.02, 9.29, 22.92033),
    2: (11.18, 8.13, 34.412013),
    3: (0.85, 4.77, 68.795018),
}


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-97.492, 1.4, 1.7725),  # 1
        (21.817, 2.46, None),
        (25.643, 3.5, 1.69895),
        (129.338, d4, None),
        (44.27, 2.8, 1.51633),  # 5
        (-44.27, 0.15, None),
        (16.584, 3.86, 1.51823),
        (107.728, 0.58, None),
        (-75.058, 7.02, 1.84666),
        (18.796, 0.56, None),  # 10
        (37.364, 3.0, 1.69895),
        (-37.364, d12, None),
        (-40.954, 2.5, 1.6668),
        (-19.368, 4.52, None),
        (-15.498, 1.4, 1.6968),  # 15
        (-116.729, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5574599A/example-5")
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
