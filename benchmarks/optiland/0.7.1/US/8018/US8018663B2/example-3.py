"""Camera lens, 8 elements, 6 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.82391, 7.26169e-05, -5.10959e-06, 4.38244e-08, -6.967612e-09),
    6: (0.0, 2.05935e-05, -1.04777e-06, 8.84156e-08, -2.25119e-09),
    14: (-26.92849, 0.000511073, -2.92185e-05, 7.49033e-07, -1.0628e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.824, 1.2, 1.48749),  # 1
    (6.6, 2.27, None),
    (11.856, 1.28, 1.51633),
    (5.0, 11.53, None),
    (18.323, 1.81, 1.6935),  # 5
    (-26.515, 4.31, None),
    (INF, 4.61, None),
    (43.943, 1.99, 1.497),
    (-9.0, 1.0, 1.74077),
    (-32.779, 0.2, None),  # 10
    (19.707, 1.0, 1.69895),
    (9.972, 2.28, 1.603),
    (-36.934, 2.87, None),
    (15.45, 1.26, 1.51633),
    (37.405, 6.03, None),  # 15
    (INF, 1.24, 1.5168),
    (INF, 0.597608, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8018663B2/example-3")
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
