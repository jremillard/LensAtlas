"""Zoom lens, 18 elements, 12.5 to 31.25 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.63  # no value depends on it

POSITIONS = {  # d12, d17, d20
    1: (28.2, 1.65, 23.3),
    2: (18.14, 17.73, 17.28),
    3: (10.94, 40.53, 1.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.17866e-06, -1.9201e-09, 2.61505e-12, -1.54892e-15, 6.8539e-19),
    16: (0.0, -9.59888e-06, 1.816e-08, -1.07471e-10, 2.56594e-13, -2.92447e-16),
    17: (0.0, -7.03453e-06, 2.19484e-08, -1.21795e-10, 3.13899e-13, -3.71003e-16),
}  # fmt: skip


def rows(d12, d17, d20):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (69.91896, 2.565, 1.772499),  # 1
        (27.1535, 12.46346, None),
        (49.07729, 1.71, 1.76385),
        (22.15839, 14.36164, None),
        (-64.84229, 1.71, 1.696797),  # 5
        (45.13753, 0.33776, None),
        (40.02401, 4.44257, 1.85478),
        (95.67024, 1.98832, None),
        (94.98543, 6.50372, 1.59522),
        (-53.0889, 0.18564, None),  # 10
        (-249.42636, 1.71, 1.772499),
        (75.90246, d12, None),
        (52.07986, 9.27522, 1.620411),
        (-32.68704, 1.2, 1.85478),
        (-65.34371, 0.171, None),  # 15
        (272.54183, 5.14077, 1.583126),
        (-67.84118, d17, None),
        (-57.79581, 1.0, 1.882997),
        (23.99271, 3.2719, 1.808095),
        (138.68879, d20, None),  # 20
        (INF, 1.97548, None),
        (34.918, 3.24931, 1.58913),
        (-319.68817, 7.0, None),
        (54.11174, 1.5, 1.800999),
        (17.05312, 4.40938, 1.717362),  # 25
        (-61.7006, 0.2, None),
        (-162.07811, 1.0, 1.800999),
        (22.00702, 3.71101, 1.496999),
        (-190.19744, 0.99405, None),
        (-692.87917, 4.23771, 1.496999),  # 30
        (-16.62727, 1.2825, 1.85478),
        (-37.8864, 42.84, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9329372B2/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
