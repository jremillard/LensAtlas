"""Camera lens, 4 elements, 4.65 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (45.7833, -0.0560287, -0.00767818, -0.0513585, 0.0, 0.0),
    2: (0.29564, 0.0182739, -0.00557093, 0.00832102, 0.0, 0.0),
    3: (-0.486482, 0.0894269, -0.00522611, 0.0174987, 0.0, 0.0),
    6: (-3.66691, -0.0488712, 0.0187423, -0.00438942, 0.000683955, -4.79752e-05),
    7: (-1.37001, -0.0402812, 0.00437933, -0.000721601, 0.000103046, -1.30196e-05),
    8: (-1.74223, -0.0436482, 0.00511354, -0.000407482, -3.85195e-06, 8.75808e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.866, 1.3, 1.525),  # 1
    (-1.483, 0.62, None),
    (-1.055, 0.68, 1.583),
    (-12.187, 0.18, None),
    (-12.187, 1.3, 1.525),  # 5
    (-1.966, 0.15, None),
    (2.126, 0.75, 1.525),
    (1.97, 1.17, None),
    (INF, 0.47, 1.5488),
    (INF, 0.2, None),  # 10
    (INF, 0.3, 1.51633),
    (INF, 0.6948953, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012765B2/example-2")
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
