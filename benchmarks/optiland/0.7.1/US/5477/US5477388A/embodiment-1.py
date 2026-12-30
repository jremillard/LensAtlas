"""Wide-angle lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

ASPHERES = {  # surface: K
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (736.951, 5.49, 1.77279),  # 1
    (99.559, 105.968, None),
    (227.925, 26.847, 1.77279),
    (86.498, 106.517, 1.60342),
    (848.627, 1.647, None),  # 5
    (159.826, 43.924, 1.60342),
    (-6698.393, 16.471, None),
    (-3216.17, 19.766, 1.57501),
    (-58.39, 10.981, 1.7481),
    (-210.44, 11.53, None),  # 10
    (-283.318, 28.002, 1.80411),
    (-104.074, 5.49, 1.80518),
    (333.225, 7.686, None),
    (-226.181, 14.824, 1.62041),
    (-93.959, 1.098, None),  # 15
    (458.139, 19.217, 1.62041),
    (-219.467, 205.941, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5477388A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            extra = {"conic": ASPHERES[first + i - 1][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
