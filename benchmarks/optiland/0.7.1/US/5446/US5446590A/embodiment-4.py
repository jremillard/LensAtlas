"""Camera finder eyepiece with adjustable focus, 4 elements, 74.286 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d8
    1: (0.56, 6.17),
    2: (2.85, 3.88),
    3: (5.32, 1.41),
}


def rows(d6, d8):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 5.1, 1.6516),  # 1
        (-65.0, 1.5, None),
        (INF, 92.8, 1.5163),
        (INF, 0.1, None),
        (218.329, 1.09, 1.8052),  # 5
        (35.454, d6, None),
        (36.529, 3.79, 1.883),
        (-81.694, d8, None),
        (-51.848, 4.72, 1.7555),
        (-85.303, 21.5, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5446590A/embodiment-4")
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
