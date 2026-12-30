"""Camera lens, 12 elements, 21.7 mm, f/1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.83717, 1.75853e-06, -6.9705e-10, 4.47705e-13),
    20: (0.105027, -2.30976e-06, 1.58987e-09, -1.42683e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (62.306, 3.2, 1.49171),  # 1
    (27.36, 14.31, None),
    (61.122, 2.5, 1.60311),
    (26.642, 15.49, None),
    (156.115, 4.98, 1.834),  # 5
    (-191.609, 3.51, None),
    (38.331, 2.0, 1.6968),
    (24.097, 5.55, None),
    (30.991, 3.27, 1.84666),
    (40.477, 12.82, None),  # 10
    (-81.437, 4.56, 1.834),
    (-35.241, 16.01, None),
    (-41.023, 2.5, 1.84666),
    (43.793, 18.5, 1.6968),
    (-43.88, 0.2, None),  # 15
    (49.901, 14.05, 1.60311),
    (1849.845, 0.2, None),
    (112.604, 7.01, 1.60311),
    (10273.679, 12.76, None),
    (48.228, 10.99, 1.49171),  # 20
    (-129.938, 4.61, None),
    (-44.538, 3.0, 1.51633),
    (6774.193, 9.914682, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5920433A/example-7")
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
