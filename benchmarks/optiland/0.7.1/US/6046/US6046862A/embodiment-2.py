"""Zoom lens, 10 elements, 10 to 27.96 mm, f/2.5 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20
    1: (0.737, 15.606, 4.101, 11.89661),
    2: (12.342, 4.003, 2.973, 13.02407),
}


def rows(d5, d11, d12, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (41.366, 1.44, 1.80518),  # 1
        (22.6, 5.48, 1.5168),
        (255.611, 0.18, None),
        (20.663, 4.0, 1.6968),
        (57.999, d5, None),  # 5
        (47.335, 1.12, 1.7725),
        (6.952, 3.07, None),
        (-40.482, 0.96, 1.7725),
        (26.522, 0.18, None),
        (13.222, 2.48, 1.84666),  # 10
        (60.177, d11, None),
        (INF, d12, None),
        (146.149, 2.04, 1.834),
        (-20.105, 0.18, None),
        (9.606, 3.39, 1.6211),  # 15
        (-46.227, 0.18, None),
        (-26.973, 4.32, 1.84666),
        (9.102, 0.8, None),
        (57.696, 2.32, 1.72),
        (-17.111, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6046862A/embodiment-2")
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
print(json.dumps(out))
