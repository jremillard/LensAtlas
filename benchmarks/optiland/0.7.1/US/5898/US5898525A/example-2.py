"""Zoom lens, 11 elements, 7.999 to 57.327 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d7, d10, d14, d19
    1: (1.14512, 4.94778, 26.705, 12.03693, 19.41829),
    2: (11.31376, 5.37363, 16.11051, 8.82229, 22.63293),
    3: (21.08048, 9.2343, 2.48312, 3.17471, 28.28051),
}


def rows(d5, d7, d10, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (67.0367, 1.6, 1.7847),  # 1
        (31.1162, 8.6, 1.62041),
        (-355.678, 0.1, None),
        (29.5164, 5.0, 1.6968),
        (85.558, d5, None),  # 5
        (135.5811, 1.2, 1.834),
        (9.5568, d7, None),
        (-58.2538, 1.5, 1.58913),
        (9.2694, 3.5, 1.84666),
        (22.5681, d10, None),  # 10
        (INF, 1.2, None),
        (23.813, 4.6, 1.5168),
        (-8.6049, 4.0, 1.60311),
        (-57.9764, d14, None),
        (197.5827, 4.0, 1.5168),  # 15
        (-21.3351, 0.1, None),
        (26.7109, 5.0, 1.497),
        (-15.0196, 2.5, 1.80518),
        (-48.0019, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5898525A/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
