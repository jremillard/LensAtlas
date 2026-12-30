"""Zoom projector lens 15.1 to 17.97 mm F/1.94, embodiment 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 15
EPD = 0.75  # no value depends on it

POSITIONS = {  # d6, d12, d21, d24
    1: (20.24, 2.8, 1.84, 0.5),
    2: (14.03, 4.19, 2.47, 4.68),
    3: (7.83, 7.0, 1.69, 8.86),
}


def rows(d6, d12, d21, d24):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (132.386, 4.0, 1.81185),  # 1
        (518.208, 0.1, None),
        (65.996, 2.5, 1.48898),
        (29.289, 8.11, None),
        (146.039, 2.5, 1.48898),  # 5
        (34.481, d6, None),
        (64.915, 2.0, 1.77582),
        (41.536, 33.85, None),
        (429.6, 2.0, 1.81028),
        (2111.95, 2.27, None),  # 10
        (41.435, 2.5, 1.70384),
        (-426.038, d12, None),
        (85.899, 1.5, 1.78968),
        (16.13, 4.28, None),
        (69.615, 2.5, 1.81028),  # 15
        (-826.347, 18.68, None),
        (-145.035, 4.59, 1.78968),
        (-25.005, 0.15, None),
        (-69.546, 4.5, 1.72305),
        (-21.058, 1.5, 1.81028),  # 20
        (142.425, d21, None),
        (272.798, 1.4, 1.70384),
        (34.236, 6.5, 1.48898),
        (-40.394, d24, None),
        (54.596, 4.0, 1.69948),  # 25
        (-195.203, 2.0, None),
        (INF, 40.0, 1.74753),
        (INF, 25.0, 1.74753),
        (INF, 6.981926, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989939B2/embodiment-11")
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
