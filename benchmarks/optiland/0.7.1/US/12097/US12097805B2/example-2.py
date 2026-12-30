"""Camera lens, 7 elements, 8.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.43  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    1: (-0.8846558, -0.000239, 2.32e-06, -6.78e-08, -1.49e-10, 2.35e-12, 2.7e-14),
    2: (0.0, -0.000885, 1.41e-06, 9.46e-07, -2.83e-08, 2.68e-10, 0.0),
    15: (0.0, -0.003, 0.000364, -2.41e-05, 1.14e-06, -1.88e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.39, 2.85, 1.697),  # 1
    (9.32, 0.5, None),
    (9.52, 2.0, 1.86),
    (3.97, 3.57, None),
    (-16.14, 1.53, 1.85),  # 5
    (-10.06, 1.13, None),
    (-9.59, 2.0, 1.576),
    (-6.11, 1.5, None),
    (INF, 0.5, None),
    (4.53, 1.69, 1.487),  # 10
    (-4.43, 0.5, None),
    (-3.76, 1.0, 1.85),
    (261.47, 0.5, None),
    (9.24, 2.42, 1.686),
    (-15.32, 0.96, None),  # 15
    (INF, 1.3, 1.516),
    (INF, 1.04, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12097805B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
