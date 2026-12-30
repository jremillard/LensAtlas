"""Miniature camera lens, 6 elements, 5.23 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.53086, 0.019494, 0.019124, -0.014705, 0.013131, -0.0009915, 0.0, 0.0),
    2: (-90.0, 0.091857, -0.10094, 0.053492, 0.022665, -0.029512, 0.0, 0.0),
    4: (-25.54, 0.49084, -1.1118, 1.82, -1.6416, 0.56303, 0.0, 0.0),
    5: (-41.532, 0.51046, -1.0183, 1.2812, 0.83516, -1.6746, 0.0, 0.0),
    6: (-78.966, 0.092694, -0.52109, 1.0336, 0.5801, -1.2598, 0.0, 0.0),
    7: (-8.7229, -0.1453, 0.32259, -0.41866, 0.8508, -0.5785, 0.0, 0.0),
    8: (90.0, -0.30806, 0.13039, -0.15145, -0.00036933, 0.026408, 0.013808, 0.0),
    9: (-37.486, -0.33256, 0.20325, -0.15185, 0.05795, -0.0043153, 0.00050463, 0.0),
    10: (-9.1374, -0.12676, -0.051808, 0.16546, -0.11539, 0.032723, -0.0031567, 0.0),
    11: (-75.5, -0.055175, -0.049383, 0.064845, -0.033073, 0.0078913, -0.00076418, 0.0),
    12: (-34.12, -0.049475, -0.0030151, 0.011448, -0.004938, 0.001219, -0.00018452, 1.2192e-05),
    13: (-87.23, -0.077527, 0.032264, -0.0089846, 0.00069144, 0.00038325, -0.00010581, 7.7559e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.393, 0.783, 1.544),  # 1
    (35.212, 0.049, None),
    (INF, 0.172, None),
    (-3.833, 0.21, 1.66),
    (14.458, 0.082, None),  # 5
    (3.346, 0.25, 1.584),
    (3.316, 0.969, None),
    (-107.709, 0.268, 1.639),
    (11.162, 0.298, None),
    (-5.221, 0.255, 1.544),  # 10
    (7.137, 0.05, None),
    (4.016, 0.618, 1.66),
    (13.049, 0.3, None),
    (INF, 0.21, 1.517),
    (INF, 0.507, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10175456B2/embodiment-5")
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
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
