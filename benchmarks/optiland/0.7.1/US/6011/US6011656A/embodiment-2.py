"""Wide zoom projection lens, 43 to 58 mm, F/2.5 to F/3. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d15
    1: (21.401, 4.0, 17.653),
    2: (8.59, 26.13, 8.33),
}


def rows(d6, d11, d15):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (75.81, 2.0, 1.793123),  # 1
        (32.21, 8.56, None),
        (459.27, 1.65, 1.700293),
        (66.01, 0.3, None),
        (41.21, 3.78, 1.85647),  # 5
        (52.44, d6, None),
        (828.0, 4.22, 1.792987),
        (-122.09, 26.15, None),
        (73.27, 11.0, 1.489414),
        (-31.06, 3.0, 1.599718),  # 10
        (-55.54, d11, None),
        (53.24, 11.0, 1.85647),
        (55.74, 12.38, None),
        (-58.56, 1.5, 1.585376),
        (58.56, d15, None),  # 15
        (-153.15, 1.8, 1.85647),
        (68.0, 11.23, 1.700293),
        (-68.0, 0.3, None),
        (160.09, 6.93, 1.700293),
        (-160.09, 0.3, None),  # 20
        (82.44, 7.23, 1.700293),
        (INF, 9.5, None),
        (INF, 40.0, 1.519039),
        (INF, 10.0, None),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6011656A/embodiment-2")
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
