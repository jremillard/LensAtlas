"""Camera lens, 9 elements, 200 mm, f/2. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d11
    1: (INF, 40.673, 22.201),
    2: (2086.4, 57.673, 5.201),
}


def rows(d6, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (207.5, 14.0, 1.50032),  # 1
        (-491.363, 0.3, None),
        (112.869, 15.5, 1.50032),
        (-610.0, 0.65, None),
        (-483.0, 5.0, 1.7552),  # 5
        (432.252, d6, None),
        (-393.0, 7.5, 1.79504),
        (-125.0, 2.6, 1.4645),
        (330.0, 21.5, None),
        (-161.181, 3.4, 1.4645),  # 10
        (64.939, d11, None),
        (138.5, 7.0, 1.6968),
        (-184.0, 2.0, 1.69895),
        (184.0, 7.0, 1.6968),
        (-132.984, 95.268131, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4176913A/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
