"""Miniature camera lens, 3 elements, 2.03 mm, f/1.33. Optiland 0.7.1.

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
    2: (5.2716, 0.096435, -1.7845, 9.1006, -27.98, 49.739, -48.503, 19.754),
    3: (21.445, -0.085606, -1.1697, 5.6335, -14.317, 18.812, -12.536, 3.4738),
    4: (-2.7651, -0.40297, -2.7, 13.469, -26.854, 27.396, -13.331, 2.2864),
    5: (-0.873, 0.11702, -1.1433, 4.3132, -6.7759, 5.696, -2.4892, 0.43684),
    6: (-8.3705, 0.11936, -0.049267, 0.0048564, -0.0024469, 0.0057198, -0.0025052, 0.0),
    7: (-144.26, 0.080378, -0.11089, 0.15919, -0.10604, 0.029266, -0.0029198, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.006, None),  # 1
    (2.92, 0.641, 1.5245),
    (-4.773, 0.447, None),
    (-0.404, 0.246, 1.5245),
    (-0.849, 0.031, None),  # 5
    (0.737, 1.279, 1.5245),
    (-13.899, 0.438, None),
    (INF, 0.21, 1.508),
    (INF, 0.5, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11885930B2/example-6")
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
