"""Wide-angle lens, 5 elements, 2.09 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.85017, -0.15778, -0.71393, 2.4351, -11.072, 0.0, 0.0, 0.0),
    3: (-67.961, -0.43776, -0.96072, 0.098665, -2.9407, 0.0, 0.0, 0.0),
    5: (-77.49, -0.85737, 0.093357, 0.55133, -25.748, 58.337, -32.228, 0.0),
    6: (-19.667, -1.5214, 2.1848, -1.6514, -0.73809, 1.5877, -0.51284, 0.0),
    7: (-1.9727, -1.0923, 2.4193, -1.6779, 1.6013, -1.8571, 0.85569, -0.12251),
    8: (-2.7726, -0.72731, 1.5257, -1.8504, 1.7061, -0.55031, 0.0, 0.0),
    9: (-1.0, -0.2192, -0.27033, 0.39291, -0.19076, 0.01782, 0.012101, -0.002662),
    10: (-5.2535, -0.13316, -0.11803, 0.2255, -0.15062, 0.05192, -0.0090997, 0.00062899),
    11: (-4.8179, -0.18894, 0.11186, -0.066405, 0.031729, -0.0087741, 0.001238, -6.9806e-05),
    12: (-8.1416, -0.0063544, -0.02686, 0.0070059, 0.00095399, -0.00099659, 0.00021521, -1.49e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.012, None),  # 1
    (2.009, 0.33, 1.544),
    (-7.407, 0.002, None),
    (INF, 0.176, None),
    (-2.992, 0.565, 1.544),  # 5
    (-1.183, 0.155, None),
    (-0.475, 0.302, 1.66),
    (-0.571, 0.03, None),
    (1.594, 0.3, 1.66),
    (0.551, 0.034, None),  # 10
    (0.562, 0.5, 1.544),
    (1.299, 0.5, None),
    (INF, 0.21, 1.517),
    (INF, 0.293, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10571660B2/embodiment-3")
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
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
