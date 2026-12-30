"""Miniature camera lens, 6 elements, 4.46 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.1201, 0.18666, -0.15382, 0.12607, -0.03812, -0.04232, 0.057212, -0.02909, 0.006954, -0.00071),
    3: (39.8015, -0.03325, 0.010325, 0.028347, -0.09429, 0.13635, -0.10834, 0.040852, -0.00343, -0.00116),
    4: (99.0, -0.03875, 0.074019, -0.09527, 0.14281, -0.16913, 0.13647, -0.07356, 0.025231, -0.004),
    5: (-35.995, 0.014116, -0.01504, 0.24184, -0.68287, 1.106, -1.1024, 0.67482, -0.23669, 0.038212),
    6: (-99.0, -0.06638, 0.072122, -0.50327, 1.5204, -2.8196, 3.1742, -2.116, 0.75679, -0.10909),
    7: (99.0, -0.05092, -0.10216, 0.2374, -0.46383, 0.61656, -0.56953, 0.34919, -0.12642, 0.020364),
    8: (-99.0, -0.07097, -0.14122, 0.23035, -0.11009, -0.11274, 0.19982, -0.12418, 0.036538, -0.00426),
    9: (-18.1836, -0.03073, -0.18632, 0.31648, -0.28209, 0.16389, -0.06314, 0.015316, -0.00209, 0.000122),
    10: (-88.9819, 0.017982, -0.10111, 0.084016, -0.02636, -0.0006, 0.002768, -0.0008, 9.78e-05, -4.6e-06),
    11: (-6.8285, -0.09542, 0.061681, -0.03909, 0.017107, -0.00309, -0.00015, 0.00014, -1.9e-05, 8.67e-07),
    12: (-1.218, -0.14092, 0.075751, -0.02639, 0.006713, -0.00117, 0.000135, -9.8e-06, 4.02e-07, -7.2e-09),
    13: (-8.4425, -0.06529, 0.029715, -0.0093, 0.001968, -0.00028, 2.75e-05, -1.7e-06, 6.08e-08, -9.6e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.5014, None),  # 1
    (1.8129, 0.7135, 1.55),
    (8.8484, 0.1126, None),
    (181.2203, 0.3, 1.67),
    (6.2716, 0.4068, None),  # 5
    (11.2851, 0.3768, 1.65),
    (64.2314, 0.2953, None),
    (86.8584, 0.2701, 1.67),
    (7.5967, 0.2005, None),
    (-29.6195, 0.8557, 1.55),  # 10
    (-1.7887, 0.7617, None),
    (-8.7798, 0.4333, 1.54),
    (1.8731, 0.3469, None),
    (INF, 0.21, 1.52),
    (INF, 0.3069, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11550123B2/embodiment-8")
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
