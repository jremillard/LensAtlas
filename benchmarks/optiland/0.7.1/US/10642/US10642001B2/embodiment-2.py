"""Miniature camera lens, 5 elements, 3.423 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.368, 0.13885, -0.025881, -0.118, 0.38379, -0.59448, 0.46382, -0.18914),
    2: (0.0, -0.077317, 0.18102, -0.21696, 0.15966, -0.82505, 1.3122, -0.62972),
    3: (0.0, -0.024456, 0.47726, -1.0726, 1.3494, -1.2807, 1.0093, -0.37974),
    4: (468.71, -0.033206, 0.33874, -0.7878, 1.5975, -2.6813, 2.5369, -0.96437),
    5: (33.257, -0.41515, 0.16321, -0.13325, -0.34567, 0.75171, -0.15332, -0.22558),
    6: (-43.425, -0.29894, 0.10255, 0.13203, -0.2666, 0.26501, 0.069981, -0.10078),
    7: (17.721, -0.042223, -0.023608, 0.27387, -0.30844, 0.20078, -0.08773, 0.017714),
    8: (-1.6154, 0.024468, -0.062459, 0.15178, -0.093807, 0.024188, -0.0028131, 0.00010409),
    9: (0.0, -0.42346, 0.47225, -0.32813, 0.14082, -0.034906, 0.0045774, -0.00024609),
    10: (-8.9495, -0.17852, 0.14456, -0.077699, 0.025552, -0.0050316, 0.00054284, -2.4229e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.38025, 0.576, 1.5439),  # 1
    (9.88765, 0.062, None),
    (-8.69315, 0.238, 1.6614),
    (22.97631, 0.348, None),
    (9.33632, 0.237, 1.6614),  # 5
    (4.71713, 0.16, None),
    (-5.95228, 0.765, 1.5439),
    (-1.28295, 0.504, None),
    (142.1579, 0.349, 1.5439),
    (1.38044, 0.4, None),  # 10
    (INF, 0.3, 1.5168),
    (INF, 0.309, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10642001B2/embodiment-2")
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
