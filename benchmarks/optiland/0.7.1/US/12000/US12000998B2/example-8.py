"""Zoom lens, 16 elements, 14.4 to 23.3 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.72  # no value depends on it

POSITIONS = {  # d8, d12, d30
    1: (19.3279, 8.5296, 20.4803),
    2: (14.5264, 8.0374, 22.8718),
    3: (9.8351, 7.3623, 25.7862),
    4: (1.5, 5.941, 33.4872),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.19707e-05, -1.76977e-08, 1.6943e-11, -8.85755e-15, 1.9766e-18),
    2: (-1.0, 7.01276e-06, 2.77908e-08, 3.97015e-11, -5.16043e-13, 6.2126e-16),
    4: (0.3632, 1.3478e-05, -1.71246e-09, 5.11129e-11, 3.88045e-13, 1.1914e-18),
    29: (0.0, -2.04742e-05, -5.87424e-08, 2.99693e-10, -3.41851e-12, 7.3793e-15),
}  # fmt: skip


def rows(d8, d12, d30):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (342.7914, 3.0, 1.58887),  # 1
        (16.1106, 11.6048, None),
        (49.2913, 2.0, 1.82098),
        (25.8983, 11.3832, None),
        (-45.4837, 1.5, 1.49782),  # 5
        (54.3748, 0.5376, None),
        (38.8825, 6.6444, 1.635257),
        (-91.9824, d8, None),
        (INF, 0.0, None),
        (33.1746, 1.1, 1.963),  # 10
        (19.3866, 4.3, 1.654152),
        (119.3997, d12, None),
        (24.1338, 1.1, 1.84666),
        (17.5, 6.2, 1.511153),
        (-363.4978, 1.5, None),  # 15
        (INF, 2.8214, None),
        (-41.4313, 1.1, 1.95375),
        (27.1802, 5.4, 1.84666),
        (-54.0998, 0.3995, None),
        (INF, -0.3, None),  # 20
        (24.5452, 6.0, 1.49782),
        (-55.5602, 0.2, None),
        (51.0776, 1.1, 1.83481),
        (17.5706, 5.0, 1.49782),
        (163.6668, 0.2, None),  # 25
        (37.0379, 7.0, 1.49782),
        (-18.4013, 1.1, 1.83481),
        (86.5739, 3.9979, None),
        (-60.3503, 2.0, 1.860999),
        (-50.2613, d30, None),  # 30
        (INF, 1.6, 1.5168),
        (INF, 1.0688, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12000998B2/example-8")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
