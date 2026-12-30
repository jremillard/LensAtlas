"""Projection lens with a very long back focus, 74.799 mm, F/4. Optiland 0.7.1.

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
DISTANCE = 2904.13  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-5.46066, 3.04901e-07, -5.4046e-11, 8.92473e-15, -1.28088e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (174.721, 4.0, 1.51825),  # 1
    (75.0, 12.04, None),
    (480.0, 4.0, 1.59143),
    (115.783, 68.45, None),
    (477.613, 12.0, 1.79191),  # 5
    (-96.4, 3.5, 1.59143),
    (126.55, 157.1, None),
    (-151.669, 3.0, 1.79191),
    (1345.502, 8.5, 1.51825),
    (-140.0, 0.34, None),  # 10
    (-1345.502, 6.7, 1.51825),
    (-177.817, 0.2, None),
    (249.379, 7.4, 1.51825),
    (-294.832, 265.0, None),
    (118.58, 12.0, 1.49383),  # 15
    (INF, 125.0, 1.4415),
    (INF, 2.0, 1.51825),
    (INF, 12.0, None),
    (INF, 1.1, 1.51825),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5795047A/table-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
