"""Wide-angle lens, 9 elements, 1.726 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.086  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    9: (-1.0434, 0.00016161, -1.0469e-05),
    16: (-0.987, -0.0019356, 0.0),
    17: (0.0, 0.00044369, 9.9655e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.365, 1.0, 1.816),  # 1
    (7.127, 2.687, None),
    (12.942, 0.9, 1.816),
    (6.256, 1.951, None),
    (20.963, 0.8, 1.8061),  # 5
    (5.569, 2.103, None),
    (-25.048, 0.9, 1.83481),
    (7.323, 3.5, 1.82115),
    (-7.101, 3.056, None),
    (33.957, 1.544, 1.56883),  # 10
    (-6.554, 0.0, None),
    (INF, 0.812, None),
    (-4.737, 0.7, 1.84666),
    (6.0, 2.147, 1.618),
    (-5.448, 0.1, None),  # 15
    (12.972, 2.8, 1.59201),
    (-4.762, 1.0, None),
    (INF, 1.8, 1.51633),
    (INF, 3.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10203487B2/example-1")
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
