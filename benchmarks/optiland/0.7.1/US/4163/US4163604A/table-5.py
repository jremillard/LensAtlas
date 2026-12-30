"""Projection lens of three elements for a television tube, 300 mm, F/1.7. Optiland 0.7.1.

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
    2: (-1.0, 1.68e-07, -8.08e-12, 2.01e-17, 1.1e-20),
    3: (-1.0, 8.14e-07, -9.2e-11, 1.32e-15, 4.6e-19),
    5: (-1.0, -3.66e-07, 3.34e-11, -1.02e-15, -5.49e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (186.8, 39.5, 1.491),  # 1
    (-188.9, 39.8, None),
    (-74.5, 4.0, 1.562),
    (208.4, 53.0, None),
    (126.1, 46.4, 1.491),  # 5
    (-169.7, 250.0178, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4163604A/table-5")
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
