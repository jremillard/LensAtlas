"""Miniature camera lens, 4 elements, 2.471 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-27.2, 1.5, -6.93, 22.4, -38.4, 24.6, 0.0),
    2: (19.2, -0.275, -1.25, 7.08, -12.1, 5.81, 0.0),
    3: (59.7, -0.312, -1.73, 9.09, -14.6, 7.43, 0.0),
    4: (3.37, 0.0836, -0.802, 2.87, -3.32, 1.38, 0.0),
    5: (6.84, 0.294, -0.423, 0.687, -0.63, 0.285, 0.0),
    6: (-4.39, -0.242, 0.35, -0.394, 0.418, -0.166, 0.0),
    7: (-0.501, -0.371, 0.136, 0.0047, -0.0108, 0.00155, -1.33e-05),
    8: (-4.79, -0.172, 0.0768, -0.0246, 0.00365, -0.000129, -2.28e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.26251, 0.465, 1.545),  # 1
    (7.65953, 0.046, None),
    (5.73675, 0.24, 1.651),
    (2.42072, 0.378, None),
    (-2.71423, 0.607, 1.545),  # 5
    (-0.69373, 0.102, None),
    (2.21222, 0.352, 1.545),
    (0.61333, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.458, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9291796B1/embodiment-1")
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
