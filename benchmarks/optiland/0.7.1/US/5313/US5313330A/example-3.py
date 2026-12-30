"""Zoom projector lens 97 to 187 mm, F/4.7, with plastic aspheres, for a flat display. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15
    1: (102.3759, 1.1197),
    2: (7.0, 96.4956),
    3: (41.2284, 39.076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 2.9965e-07, 2.8973e-11, 1.3936e-14, -8.9923e-18, 2.9474e-21, -1.1117e-25),
    4: (-1.0, -6.887e-07, 8.041e-11, 4.2015e-14, -4.7154e-17, -3.2149e-21, 1.5225e-24),
    5: (0.0, -3.5344e-07, 2.0136e-10, -3.6244e-14, -4.3459e-18, -3.7854e-21, 1.2806e-24),
    8: (0.0, -1.2643e-07, -9.5958e-12, -3.1636e-15, 5.7683e-18, -3.2113e-21, 2.2571e-25),
    14: (0.0, -3.8316e-07, -3.6409e-11, -1.2259e-14, -1.4381e-18, 2.2317e-21, -7.5346e-25),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.11596, None),  # 1
        (132.1436, 8.3, 1.49354),
        (57.8077, 49.07854, None),
        (-83.7485, 5.0, 1.49354),
        (772.3318, 0.33552, None),  # 5
        (206.9599, 11.09166, 1.7343),
        (-924.9597, d7, None),
        (95.0301, 21.5, 1.49354),
        (-248.3701, 30.78008, None),
        (-88.5629, 8.6, 1.7343),  # 10
        (338.0039, 0.3, None),
        (212.3057, 29.2026, 1.64128),
        (-83.6662, 0.3, None),
        (3349.2141, 9.5, 1.49354),
        (-747.2829, d15, None),  # 15
        (INF, 5.0, 1.52458),
        (INF, -100.0, None),
        (INF, 274.9989, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5313330A/example-3")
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
