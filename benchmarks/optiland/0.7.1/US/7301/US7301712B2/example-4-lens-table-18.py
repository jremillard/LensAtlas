"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.8547, -0.19182, 0.15418, -0.65395, 0.50643),
    3: (-2.9572, -0.15178, -0.015283, 0.056949, -0.051828),
    4: (0.0, 0.056577, 0.032526, -0.019586, 0.0022295),
    5: (-6.2752, 0.042023, 0.041358, 0.0045499, -0.0091887),
    6: (0.0, -0.039926, 0.035414, -0.019119, 0.0025213),
    7: (0.0, 0.044096, -0.013953, -0.0011535, -0.00013319),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-3.756, 1.197, 1.52542),
    (-0.7727, 0.1, None),
    (6.21, 0.6, 1.58423),
    (0.9511, 0.5038, None),  # 5
    (4.5116, 0.7107, 1.52542),
    (29.5761, 0.7, None),
    (INF, 1.0, 1.51633),
    (INF, 0.3371, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-4-lens-table-18")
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
