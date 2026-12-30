"""Miniature camera lens, 4 elements, 2.84 mm, f/1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.191, 0.059683, 0.17068, -0.42346, 0.59615, -0.60392, 0.3745, -0.10831),
    2: (-8.6836, -0.21376, 0.44803, -0.73368, 0.64665, -0.29347, 0.045643, -0.00028687),
    3: (-1.5553, -0.54299, 1.3536, -2.7445, 2.9803, -1.811, 0.60041, -0.082037),
    4: (-4.0731, 0.27617, -0.44873, 0.39098, -0.7412, 1.0577, -0.68768, 0.16152),
    5: (-99.0, -0.50225, 1.7339, -3.9157, 5.1997, -4.1865, 1.8853, -0.36852),
    6: (-49.0952, -1.0429, 2.4458, -4.341, 4.9848, -3.4907, 1.3379, -0.2098),
    7: (-5.29, 0.053609, -0.17358, 0.11919, -0.042196, 0.0090643, -0.0011555, 6.2896e-05),
    8: (-0.2187, 0.080191, -0.27357, 0.20542, -0.090242, 0.023192, -0.0031556, 0.00016999),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5026, 0.2871, 1.62),  # 1
    (1.042, 0.1092, None),
    (0.7877, 0.4239, 1.53),
    (1.4859, 0.7277, None),
    (-33.144, 0.3435, 1.53),  # 5
    (1.3931, 0.1703, None),
    (0.6651, 0.8166, 1.53),
    (1.9542, 0.3012, None),
    (INF, 0.21, 1.52),
    (INF, 0.6106, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11175478B2/embodiment-5")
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
print(json.dumps(out))
