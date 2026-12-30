"""Near-infrared lens, 4 elements, 3.7999 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.332, 0.0188, -0.0885, 0.299, -0.265),
    2: (0.0, 0.0843, -0.0534, 0.00359, 0.0),
    4: (3.12, 0.319, -0.84, 0.0, 0.0),
    5: (1.67, 0.675, 4.41, 0.0, 0.0),
    6: (8.23, 0.564, 0.0, 0.0, 0.0),
    7: (0.0, 0.00828, -3.63, 26.0, 0.0),
    8: (0.0, -1.44, 0.244, 0.0, 0.0),
    9: (0.0, -2.05, 6.47, -2.27, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.76, 0.608, 1.6175),  # 1
    (6.61, 0.08, None),
    (INF, 0.02, None),
    (1.2, 0.282, 1.6175),
    (0.567, 0.274, None),  # 5
    (-0.921, 0.281, 1.6175),
    (0.525, 0.237, None),
    (-148.0, 0.419, 1.6175),
    (-0.789, 0.1, None),
    (INF, 0.3, 1.5085),  # 10
    (INF, 0.1, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-6")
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
