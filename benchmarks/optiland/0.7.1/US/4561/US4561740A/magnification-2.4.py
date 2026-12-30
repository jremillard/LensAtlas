"""Speaker desk projector, 2.4 times, with the two extra lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3.331  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (-0.90131, 1.41e-10, 4.27e-15),
    3: (0.88711, -5.18e-10, -1.01e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.03, 1.4913),  # 1
    (-205.4232, 17.46, None),
    (178.2214, 2.03, 1.4913),
    (INF, 432.4, None),
    (62.941, 8.0, 1.5168),  # 5
    (127.001, 38.5, None),
    (112.047, 12.55, 1.5225),
    (-112.047, 7.1, None),
    (-59.44, 3.65, 1.5814),
    (221.433, 6.818, None),  # 10
    (-99.45, 11.12, 1.5311),
    (-50.9, 6.55, None),
    (-71.25, 3.0, 1.5168),
    (-234.048, 761.521, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4561740A/magnification-2.4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
radius, thickness, index = ROWS[4]
out["f_3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
out["track"] = None  # this program cannot calculate it
print(json.dumps(out))
