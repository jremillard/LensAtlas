"""Zoom lens, 9 elements, 100 to 186.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (62.524, 10.014, 106.518457),
    2: (26.901, 34.922, 106.346183),
    3: (2.565, 67.087, 105.685169),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (100.759, 4.36, 1.6968),  # 1
        (46.109, 20.7, None),
        (-189.424, 3.86, 1.6968),
        (-436.516, 0.28, None),
        (58.239, 6.9, 1.78472),  # 5
        (71.219, d6, None),
        (65.405, 9.25, 1.62041),
        (-284.555, 6.35, None),
        (62.534, 9.94, 1.6516),
        (-140.312, 5.52, 1.74077),  # 10
        (302.355, 3.31, None),
        (-103.484, 2.48, 1.834),
        (56.398, 5.47, None),
        (-1097.121, 6.4, 1.72342),
        (-60.387, d15, None),  # 15
        (-87.445, 4.17, 1.50137),
        (-87.567, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4730907A/embodiment-3")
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
