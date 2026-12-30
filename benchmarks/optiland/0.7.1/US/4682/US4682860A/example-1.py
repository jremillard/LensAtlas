"""Zoom lens, 8 elements, 40 to 60 mm. Optiland 0.7.1.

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

POSITIONS = {  # d10, d16
    1: (14.5511, 5.360165),
    2: (0.7736, 35.00133),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (29.848, 3.0, 1.62588),  # 1
        (-156.733, 4.114, None),
        (-20.564, 1.623, 1.80518),
        (126.036, 1.5, None),
        (-25.326, 3.0, 1.60311),  # 5
        (-18.917, 2.465, None),
        (-108.301, 2.473, 1.60311),
        (-27.153, 0.085, None),
        (71.705, 2.448, 1.60311),
        (-55.851, d10, None),  # 10
        (-43.935, 2.618, 1.7552),
        (-27.477, 3.689, None),
        (-28.851, 1.445, 1.65844),
        (-214.464, 6.638, None),
        (-23.055, 1.615, 1.70154),  # 15
        (-37.823, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682860A/example-1")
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
