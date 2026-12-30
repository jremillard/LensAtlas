"""Projection lens for a television tube, 102.36 mm, F/1.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.326, 1.04e-07, -1.5e-11, 3.75e-15, -2.64e-19),
    3: (0.01, -1.15e-07, -3.12e-11, 4.57e-15, -3.11e-18),
    6: (0.01, 2.23e-07, 9.48e-11, -4.75e-14, 8.94e-18),
    8: (0.01, 2.76e-07, 2.18e-10, -1.19e-13, 0.0),
    9: (0.01, -3.49e-06, 3.29e-09, -1.41e-12, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (295.368, 9.104, 1.491),  # 1
    (774.508, 122.0, None),
    (66.132, 20.712, 1.491),
    (303.415, 5.397, None),
    (114.519, 12.406, 1.491),  # 5
    (-781.546, 29.954, None),
    (INF, 5.0, 1.491),
    (-609.533, 29.426, None),
    (-47.954, 2.0, 1.491),
    (INF, 1.782083, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-10")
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
