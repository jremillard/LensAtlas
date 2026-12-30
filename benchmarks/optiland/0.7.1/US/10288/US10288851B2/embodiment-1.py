"""Infrared lens, 4 elements, 1.699 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.27466, -0.39893, 7.8566, -84.021, 444.13, -1266.8, 1610.4),
    4: (63.662, 0.001688, -3.6812, 5.743, 17.782, -259.29, 460.95),
    5: (1.8161, -0.51411, 8.8049, -158.82, 1120.6, -3879.5, 5107.2),
    6: (-0.65277, -0.12423, 1.7319, -10.121, 29.003, -1.6899, -26.775),
    7: (-0.4043, -0.4916, 7.9295, -42.593, 120.38, -162.4, 91.947),
    8: (0.043858, 0.12077, -1.2569, 2.5537, -2.1306, -0.28484, 1.2878),
    9: (-22.341, -0.044897, -0.57529, 0.72495, -0.35764, 0.084731, -0.0084494),
    10: (-181.95, 0.16967, -1.0082, 1.3741, -0.91495, 0.29871, -0.037882),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.054, None),  # 1
    (INF, -0.054, None),
    (0.927, 0.397, 1.5275),
    (4.238, 0.251, None),
    (-1.712, 0.33, 1.6157),  # 5
    (-0.76, 0.246, None),
    (-0.627, 0.43, 1.5275),
    (-1.03, 0.03, None),
    (2.628, 0.465, 1.5275),
    (2.938, 0.278, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10288851B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
