"""Zoom lens, 20 elements, 29.01 to 293.62 mm, f/3.37 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d15, d16, d22, d25, d33, d37, d38
    1: (1.0, 7.6, 13.3, 17.85, 1.3, 22.28, 2.04, 2.13, 39.43929),
    2: (24.47, 12.96, 7.65, 12.17, 6.37, 12.98, 0.47, 20.18, 39.41395),
    3: (49.93, 17.88, 0.47, 1.16, 11.0, 0.46, 7.56, 38.55, 39.35179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 4.85872e-06, -2.45613e-09, 2.0532e-11, -9.53801e-14, 1.22963e-16),
    19: (0.0, 3.36075e-07, -5.40669e-09, -1.19043e-11, 0.0, 0.0),
    30: (0.0, 3.9897e-06, 5.13108e-09, -2.36767e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d8, d15, d16, d22, d25, d33, d37, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (105.399, 2.9, 1.846658),  # 1
        (65.146, 0.69, None),
        (66.481, 9.6, 1.5924),
        (2247.452, 0.15, None),
        (77.227, 5.78, 1.729157),  # 5
        (296.702, d6, None),
        (-211.721, 1.5, 1.772499),
        (22.555, d8, None),
        (-1356.061, 2.93, 1.805181),
        (-42.608, 1.0, 1.882997),  # 10
        (55.575, 0.15, None),
        (44.532, 3.2, 1.84666),
        (-691.545, 1.54, None),
        (-46.696, 1.1, 1.882997),
        (-3613.461, d15, None),  # 15
        (INF, d16, None),
        (INF, 0.0, None),
        (44.529, 5.15, 1.603112),
        (-62.539, 0.15, None),
        (48.533, 7.54, 1.696797),  # 20
        (-24.694, 1.15, 2.02204),
        (-121.827, d22, None),
        (-89.876, 4.8, 1.84666),
        (-18.504, 1.1, 1.834807),
        (65.409, d25, None),  # 25
        (50.719, 1.5, 1.84666),
        (28.316, 8.11, 1.603112),
        (-50.456, 0.15, None),
        (401.413, 4.91, 1.51633),
        (-41.026, 0.15, None),  # 30
        (146.253, 8.05, 1.639799),
        (-22.289, 1.2, 1.901355),
        (-307.942, d33, None),
        (-98.739, 1.3, 1.882997),
        (41.939, 1.12, None),  # 35
        (34.991, 2.85, 1.846658),
        (58.689, d37, None),
        (INF, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6147810A/example-9")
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
