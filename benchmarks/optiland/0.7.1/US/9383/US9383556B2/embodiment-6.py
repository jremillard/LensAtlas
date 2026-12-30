"""Infrared lens, 4 elements, 5.57 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.86  # um
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.62631, 0.019453, -0.01272, 0.038693, -0.042778, 0.024561, -0.0062831, 0.0),
    3: (-19.971, 0.0056481, -0.025559, 0.029807, -0.022725, 0.0004391, 0.0, 0.0),
    4: (-0.76679, -0.0046694, 0.04354, -0.12582, 0.13687, -0.058581, 0.0, 0.0),
    5: (-13.88, -0.14801, 0.30495, -0.33256, 0.20962, -0.068779, 0.01062, 0.0),
    6: (0.15936, 0.09986, -0.02583, 0.065435, -0.079912, 0.030144, -0.0023233, 0.0),
    7: (-7.8955, -0.17976, 0.20609, -0.15744, 0.092161, -0.040336, 0.010528, -0.0011362),
    8: (-0.95582, 0.037947, -0.0034194, -0.0016448, 0.00019802, 3.52e-05, -4.1954e-06, 0.0),
    9: (-1.8763, -0.003694, 0.0029676, -0.0016018, -3.933e-05, 0.00010239, -1.8533e-05, 1.1049e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.374, None),  # 1
    (1.776, 0.892, 1.535),
    (7.708, 0.698, None),
    (-1.729, 0.536, 1.619),
    (-1.946, 0.337, None),  # 5
    (-1.675, 0.608, 1.569),
    (-1.516, 1.11, None),
    (-2.518, 0.4, 1.523),
    (-14.639, 0.6, None),
    (INF, 0.1, 1.506),  # 10
    (INF, 0.829, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9383556B2/embodiment-6")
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
