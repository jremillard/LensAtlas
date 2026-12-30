"""Copying lens with movable groups, magnification 0.653 to 1.53, wide angle. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d8, d9, d14, d17
    1: (254.307, 28.17, 1.042, 1.042, 28.17, 254.307),
    2: (317.554, 30.014, 0.522, 0.522, 30.014, 188.536),
    3: (188.536, 30.014, 0.522, 0.522, 30.014, 317.554),
}


def rows(d3, d8, d9, d14, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (82.88, 8.014, 1.72825),  # 1
        (174.4465, 2.5, 1.6425),
        (39.6745, d3, None),
        (66.4647, 6.186, 1.834),
        (164.0424, 2.278, None),  # 5
        (358.5615, 13.898, 1.6727),
        (37.4018, 16.905, 1.6502),
        (INF, d8, None),
        (INF, d9, None),
        (INF, 16.905, 1.6502),  # 10
        (-37.4018, 13.898, 1.6727),
        (-358.5615, 2.278, None),
        (-164.0424, 6.186, 1.834),
        (-66.4647, d14, None),
        (-39.6745, 2.5, 1.6425),  # 15
        (-174.4465, 8.014, 1.72825),
        (-82.88, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4812021A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["length_1"] = None  # this program cannot calculate it
out["length_2"] = None  # this program cannot calculate it
print(json.dumps(out))
