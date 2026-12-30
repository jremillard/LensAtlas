"""Zoom lens, 15 elements, 20.2 to 70.2 mm, f/4.1 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24, d32
    1: (1.87, 9.767, 5.4, 4.18, 2.64908),
    2: (14.942, 4.197, 1.669, 17.541, 2.588753),
    3: (22.023, 1.78, 1.089, 22.191, 2.623422),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -0.00011449, -4.0063e-07, 1.9296e-12, -8.055e-12, 6.0989e-14),
    28: (0.0, -4.1378e-07, 1.0694e-08, -2.3259e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d24, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (138.245, 1.3, 1.8335),  # 1
        (54.039, 6.09, 1.58913),
        (-242.248, 0.1, None),
        (30.432, 4.5, 1.7545),
        (61.106, d5, None),  # 5
        (50.477, 1.0, 1.834),
        (10.3, 4.8, None),
        (-37.077, 1.0, 1.7545),
        (19.409, 0.21, None),
        (16.272, 3.7, 1.7985),  # 10
        (-42.917, 0.917, None),
        (-16.998, 1.3, 1.6968),
        (-83.356, d13, None),
        (INF, 0.8, None),
        (24.573, 3.2, 1.6172),  # 15
        (-28.989, 0.1, None),
        (28.797, 4.8, 1.5168),
        (-12.357, 1.339, 1.80741),
        (105.532, d19, None),
        (28.973, 4.76, 1.58267),  # 20
        (-19.633, 1.588, None),
        (-167.579, 0.04, 1.5179),
        (-167.579, 1.4, 1.80741),
        (29.32, d24, None),
        (32.298, 4.194, 1.62346),  # 25
        (1607.174, 2.54, None),
        (171.729, 1.1, 1.84666),
        (31.216, 2.5, None),
        (INF, 3.2, 1.5168),
        (INF, 0.5, None),  # 30
        (INF, 13.8, 1.5168),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6249383B1/embodiment-1")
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
