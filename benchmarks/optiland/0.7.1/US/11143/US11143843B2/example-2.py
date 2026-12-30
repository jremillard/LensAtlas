"""Dot projector lens, 2 lenses, 3.13 mm, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.6149, -0.066061, 0.10707, -5.2668, 33.949, -123.15, 223.54, -169.54),
    2: (-4.5433, 0.64678, -3.78, 110.27, -1600.6, 12745.0, -52495.0, 87013.0),
    3: (2.8479, -0.047767, -0.23954, 0.39808, -17.446, 145.17, -774.84, 67.842),
    4: (-0.0591, -0.0028044, 0.0015669, -0.038248, 0.13579, -0.29681, 0.31658, -0.13674),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.1529, 1.1969, 1.79),  # 1
    (1.578, 0.5031, None),
    (-0.9235, 1.2, 1.76),
    (-1.0068, 0.05, None),
    (INF, 1000.0, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11143843B2/example-2")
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
