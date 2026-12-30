"""Zoom lens for a video camera, 11 elements, 1 to 9.66 mm, f/1.65 to 3.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d13, d15, d18, d22
    1: (0.12, 0.79, 0.96, 0.84, 0.34, 0.6744),
    2: (2.43, 0.16, 0.35, 0.59, 0.6, 0.6818),
    3: (2.82, 0.1, 0.17, 0.99, 0.2, 0.6739),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-2.53361, 0.000827549, -0.043555, 1.25833, -6.76378, 4.04097),
    14: (-0.50682, -0.0248837, 0.0211642, -0.00884008, 0.0, 0.0),
    15: (-2313.11, 0.0025176, 0.0337468, -0.0218694, 0.00300891, 0.0),
    18: (-33.3565, -0.0738446, 0.22309, -0.234178, 0.098442, 0.0172948),
}  # fmt: skip


def rows(d5, d12, d13, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (11.656, 0.17, 1.84666),  # 1
        (3.415, 0.83, 1.772499),
        (-28.421, 0.04, None),
        (3.038, 0.44, 1.804),
        (6.343, d5, None),  # 5
        (2.172, 0.12, 1.882997),
        (0.736, 0.31, None),
        (-1.116, 0.12, 1.882997),
        (2.54, 0.02, None),
        (1.764, 0.35, 1.84666),  # 10
        (-1.655, 0.12, 1.834807),
        (-8.048, d12, None),
        (INF, d13, None),
        (1.558, 0.65, 1.58313),
        (-35.214, d15, None),  # 15
        (1.809, 0.12, 1.92286),
        (1.073, 0.77, 1.6779),
        (-2.93, d18, None),
        (-11.272, 0.12, 1.834807),
        (3.507, 0.18, None),  # 20
        (INF, 0.9, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587280B2/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
