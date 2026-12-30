"""Zoom lens, 6 elements, 52.5 to 9.25 mm, f/2.17 to 1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d12, d14
    1: (30.982, 1.4, 9.0, 5.0, 14.757705),
    2: (14.726, 17.656, 4.977, 9.023, 14.760492),
    3: (2.0, 30.382, 7.05, 6.95, 14.760925),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00010026, -1.0307e-06, -3.1344e-09),
    10: (0.0, -5.6905e-05, 1.9832e-07, -6.4948e-09),
    12: (0.0, 2.3776e-07, 3.0464e-08, -2.5016e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (29.526, 1.5, 1.84666),  # 1
        (20.795, 1.4, None),
        (22.329, 5.1, 1.713),
        (392.438, d4, None),
        (-67.208, 1.2, 1.7725),  # 5
        (8.412, 3.7, None),
        (61.292, 1.9, 1.84666),
        (-70.382, d8, None),
        (INF, d9, None),
        (25.172, 7.3, 1.618),  # 10
        (-10.512, 1.5, 1.84666),
        (-16.357, d12, None),
        (INF, 5.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-26")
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
