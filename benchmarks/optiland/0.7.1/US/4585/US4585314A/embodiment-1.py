"""Reading lens for copiers with two magnifications, 33.0229 and 41.2932 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d12
    1: (303.908, 10.51, 38.5796),
    2: (302.639, 2.94, 46.0585),
}


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (94.093, 2.0, 1.76651),  # 1
        (16.997, 5.96, None),
        (21.422, 2.39, 1.76168),
        (31.905, d4, None),
        (24.705, 3.26, 1.69979),  # 5
        (-1900.55, 0.5, None),
        (22.59, 3.49, 1.69979),
        (-971.434, 3.73, None),
        (-25.537, 1.15, 1.81265),
        (18.664, 2.24, None),  # 10
        (-391.15, 1.97, 1.76651),
        (-17.578, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4585314A/embodiment-1")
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
