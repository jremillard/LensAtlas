"""Wide-angle lens, 3 elements, 1.5 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.83  # um
STOP = 3
EPD = 0.075  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-19.02, 0.64127, -16.658, 149.91, -738.13, 1810.4, -1785.1, 0.0),
    2: (-28.978, -3.4861, 31.572, -298.02, 2004.4, -7562.4, 11759.0, 0.0),
    4: (-0.35042, -3.1525, 65.038, -568.87, 3047.5, -7990.4, 8425.0, 0.0),
    5: (-3.3265, -3.5717, 19.678, -66.722, 127.91, -111.59, 29.689, 0.0),
    6: (-64.241, 1.2312, -2.8828, 2.7424, -0.037008, -1.9881, 1.4226, -0.31501),
    7: (-23.035, -0.71902, 2.8905, -6.6114, 8.3281, -5.8095, 2.0974, -0.30514),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.467, 0.677, 1.569),  # 1
    (-1.006, -0.089, None),
    (INF, 0.42, None),
    (-0.431, 0.607, 1.569),
    (-0.25, 0.026, None),  # 5
    (-0.969, 0.38, 1.569),
    (0.592, 0.32, None),
    (INF, 0.3, 1.517),
    (INF, 0.2231, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9316819B2/embodiment-5")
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
