"""Zoom lens, 13 elements, 102.5 to 390 mm, f/4.6 to 6.9. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10, d18, d24
    1: (4.0, 63.3, 32.868, 45.492327),
    2: (45.894, 35.005, 19.269, 85.381082),
    3: (95.368, 3.801, 0.999, 131.650742),
}


def rows(d6, d10, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (124.624, 2.607, 1.85),  # 1
        (81.092, 0.1, None),
        (81.092, 8.0, 1.4931),
        (-2306.804, 0.2, None),
        (130.98, 4.736, 1.48749),  # 5
        (1509.547, d6, None),
        (-236.683, 1.464, 1.744),
        (38.455, 4.526, None),
        (44.889, 3.014, 1.7552),
        (328.184, d10, None),  # 10
        (-38.836, 1.594, 1.84666),
        (178.337, 2.7, None),
        (-364.086, 3.503, 1.5927),
        (-38.572, 1.461, None),
        (238.824, 4.512, 1.51823),  # 15
        (-42.631, 0.1, None),
        (48.402, 4.62, 1.48749),
        (-1238.911, d18, None),
        (64.228, 1.2, 1.7545),
        (33.864, 3.974, None),  # 20
        (-115.912, 3.225, 1.67339),
        (-30.12, 0.01, 1.514),
        (-30.12, 1.224, 1.6968),
        (422.978, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5701204A/embodiment-2")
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
