"""Projection lens, 7 elements, 259.729 mm, f/1.45. Optiland 0.7.1.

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
DISTANCE = 5615.050603  # of the object

ASPHERES = {  # surface: K, A4, A6
    9: (0.703666, 0.0, 0.0),
    10: (-5.60962, 0.0, 0.0),
    11: (-0.8984, -2.09391e-08, 3.26864e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (304.403, 18.0, 1.59143),  # 1
    (3129.676, 1.0, None),
    (173.581, 24.0, 1.68082),
    (666.633, 22.05, None),
    (-1577.059, 9.0, 1.76168),  # 5
    (184.935, 56.84, None),
    (314.512, 15.0, 1.68082),
    (-1231.735, 67.33, None),
    (280.976, 33.5, 1.49383),
    (-614.804, 78.35, None),  # 10
    (-96.269, 5.0, 1.49383),
    (INF, 22.27, 1.4),
    (INF, 16.0, 1.54),
    (4000.0, 0.697663, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4792218A/embodiment-2")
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
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
