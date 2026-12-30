"""Projection zoom lens, 13 elements, 28.82 to 34.43 mm, f/1.8 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d14, d17, d22, d27
    1: (4.86, 8.34, 1.85, 8.57, 0.5, 6.031708),
    2: (3.37, 5.82, 3.68, 8.38, 2.87, 6.036783),
    3: (1.87, 2.5, 5.8, 7.95, 6.0, 6.038963),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-9.785724, 1.117266e-06, 2.767939e-09, -1.361241e-11, 2.009707e-14),
}  # fmt: skip


def rows(d7, d12, d14, d17, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-1000.0, 3.12, 1.77583),  # 1
        (-75.204, 0.3, 1.5716),
        (-52.577, 0.15, None),
        (95.547, 1.5, 1.72355),
        (22.798, 5.43, None),  # 5
        (-47.47, 1.5, 1.83007),
        (143.093, d7, None),
        (-466.401, 2.77, 1.82288),
        (-49.985, 0.15, None),
        (32.665, 1.5, 1.487),  # 10
        (22.659, 3.2, 1.83364),
        (53.494, d12, None),
        (25.138, 3.72, 1.487),
        (-177.5, d14, None),
        (INF, 2.04, None),  # 15
        (104.736, 1.5, 1.66301),
        (19.977, d17, None),
        (-13.506, 1.5, 1.79814),
        (82.46, 6.03, 1.59085),
        (-19.28, 0.52, None),  # 20
        (-2066.276, 5.05, 1.78),
        (-32.904, d22, None),
        (66.123, 4.5, 1.80841),
        (-132.913, 1.82, None),
        (INF, 41.5, 1.62299),  # 25
        (INF, 2.6, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7151636B2/embodiment-2")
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
