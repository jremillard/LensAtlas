"""Camera finder eyepiece with adjustable focus, 3 elements, 66.501 mm. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (3.605, 0.34),
    2: (2.874, 1.072),
    3: (0.711, 3.234),
}


def rows(d4, d8):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 79.611, 1.51633),  # 1
        (INF, 1.5, None),
        (-63.2638, 1.275, 1.72825),
        (48.6134, d4, None),
        (52.3338, 2.774, 1.617),  # 5
        (-88.3836, 0.346, None),
        (44.4589, 2.313, 1.7725),
        (-463.3046, d8, None),
        (INF, 0.848, 1.51633),
        (INF, 18.0, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5659427A/example-5")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["diopters_1"] = None  # this program cannot calculate it
out["diopters_2"] = None  # this program cannot calculate it
out["diopters_3"] = None  # this program cannot calculate it
print(json.dumps(out))
