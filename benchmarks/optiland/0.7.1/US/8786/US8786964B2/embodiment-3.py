"""Miniature camera lens, 3 elements, 2.09 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.62938, -0.26995, 0.77484, -16.234, 27.383, -19.257, -0.00039326, 0.0),
    2: (-29.05, -0.55626, -6.4299, 78.363, -237.63, -270.66, -0.0003838, 0.0),
    3: (-29.826, -0.39023, 8.8638, -60.647, 484.68, -1520.6, -0.0003901, 0.0),
    4: (-1.0, 0.26801, 3.0255, -2.9066, 60.23, -114.75, -0.00038731, 0.0),
    5: (-1.0, -1.0073, -2.2003, 12.438, -18.569, -139.1, 15.759, 764.18),
    6: (2.4004, -0.41539, 0.16023, -0.2941, 0.21564, 0.104, -0.42798, 0.22504),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.823, 0.32, 1.544),  # 1
    (-3.466, 0.057, None),
    (-4.099, 0.27, 1.64),
    (3.578, 0.36, None),
    (-27.712, 0.75, 1.544),  # 5
    (2.53, 0.2, None),
    (INF, 0.2, 1.517),
    (INF, 0.236, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8786964B2/embodiment-3")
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
