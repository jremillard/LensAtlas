"""Wide-angle lens, 5 elements, 0.916 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.046  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-5.3385, 0.025335, -0.0070095, 0.00032252, 0.0002363, -5.9518e-05, 6.0128e-06, -2.3539e-07),
    5: (-4.4212, 0.29664, -0.24729, 0.24551, -0.18543, 0.082815, -0.018832, 0.0016342),
    8: (-1.0122, -0.013115, 0.035738, -0.13924, 0.20801, -0.15125, 0.057395, -0.0083677),
    9: (-0.69839, 0.11546, -0.32478, 0.59919, -0.89274, 0.96251, -0.60045, 0.1352),
    10: (-0.69839, 0.11546, -0.32478, 0.59919, -0.89274, 0.96251, -0.60045, 0.1352),
    11: (-1.9614, 0.048855, -0.050578, 0.15968, -0.18588, 0.10371, -0.028589, 0.0031232),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -7.432, None),  # 1
    (9.402, 1.0, 1.8557),
    (2.799, 2.06, None),
    (-10.92, 0.7, 1.544),
    (1.213, 1.5, None),  # 5
    (2.526, 2.01, 1.7913),
    (-35.06, 0.06, None),
    (1.958, 0.7, 1.6613),
    (0.771, 0.0, None),
    (0.771, 1.417, 1.544),  # 10
    (-2.307, 0.5, None),
    (INF, 0.4, 1.5233),
    (INF, 0.3, None),
    (INF, 0.4, 1.5168),
    (INF, 0.404, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12313823B2/embodiment-2")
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
