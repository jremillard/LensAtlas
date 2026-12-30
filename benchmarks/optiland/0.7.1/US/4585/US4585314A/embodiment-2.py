"""Reading lens for copiers with two magnifications, 28.6195 and 36.5594 mm. Optiland 0.7.1.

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
    1: (263.562, 8.66, 33.0911),
    2: (269.561, 1.45, 40.1147),
}


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (89.339, 1.74, 1.76651),  # 1
        (15.329, 5.85, None),
        (19.517, 2.08, 1.76168),
        (28.74, d4, None),
        (21.938, 3.16, 1.69979),  # 5
        (-105.87, 0.47, None),
        (17.205, 2.64, 1.69979),
        (50.988, 3.24, None),
        (-31.108, 1.0, 1.81265),
        (14.83, 1.75, None),  # 10
        (404.91, 2.16, 1.76651),
        (-17.427, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4585314A/embodiment-2")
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
