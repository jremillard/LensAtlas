"""Miniature camera lens, 4 elements, 2.11 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.0618906, -0.110117, 0.290118, -1.16965, 0.0, 0.0, 0.0),
    3: (1.0, -0.269016, -0.212778, 0.375035, -0.747006, 0.0, 0.0, 0.0),
    4: (1.0, -0.732224, 0.199377, 0.0333787, -0.260534, 0.365807, 0.0, 0.0),
    5: (-56.7407, -0.37136, 0.347303, -0.231666, -0.0855759, 0.0795842, 0.0, 0.0),
    6: (-5.20512, 0.429941, -1.96446, 5.87768, -11.74, 13.9559, -9.15118, 2.51867),
    7: (-2.81477, -0.223265, 0.0492228, 0.0874707, -0.0928397, -0.00945564, 0.0284498, 0.0),
    8: (-2.83324, -0.222591, 0.0790267, -0.00493118, -0.0115466, -0.0166726, 0.023704, -0.00753843),
    9: (-2.68254, -0.182116, 0.0788176, 0.00659884, -0.0547656, 0.0427195, -0.0141052, 0.00171068),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.003, None),  # 1
    (2.25474, 0.608, 1.544),
    (-4.033, 0.224, None),
    (-2.93604, 0.257, 1.64),
    (10.3093, 0.171, None),  # 5
    (-2.74315, 0.729, 1.544),
    (-0.76245, 0.05, None),
    (0.82146, 0.345, 1.64),
    (0.5071, 0.6, None),
    (INF, 0.21, 1.516),  # 10
    (INF, 0.355, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8508863B2/embodiment-7")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
