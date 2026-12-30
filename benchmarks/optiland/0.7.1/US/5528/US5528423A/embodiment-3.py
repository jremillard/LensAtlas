"""Zoom lens, 15 elements, 24.7 to 82.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d23, d29
    1: (1.7, 12.167, 5.5, 37.432419),
    2: (18.77, 4.742, 1.9, 52.955617),
    3: (29.409, 0.8, 0.9, 65.397455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    26: (0.0, -3.5584233e-05, -5.3219723e-08, -4.4470087e-10, 2.6082273e-12, -3.6865428e-15),
}  # fmt: skip


def rows(d5, d14, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (137.513, 2.0, 1.8335),  # 1
        (74.074, 4.9, 1.618),
        (382.994, 0.1, None),
        (48.894, 5.3, 1.6968),
        (162.786, d5, None),  # 5
        (55.474, 1.2, 1.878),
        (13.407, 5.8, None),
        (-39.715, 3.0, 1.67339),
        (-18.519, 1.047, 1.7725),
        (33.245, 0.291, None),  # 10
        (27.007, 3.2, 1.75),
        (-100.0, 1.77, None),
        (-28.571, 1.067, 1.7545),
        (-42.242, d14, None),
        (INF, 1.0, None),  # 15
        (43.077, 2.5, 1.51728),
        (-257.27, 0.12, None),
        (29.741, 3.0, 1.691),
        (183.651, 1.6, None),
        (-55.769, 2.3, 1.691),  # 20
        (-32.674, 1.8, None),
        (-22.701, 1.3, 1.84666),
        (-44.92, d23, None),
        (31.509, 5.1, 1.5168),
        (-32.771, 4.0, None),  # 25
        (-501.251, 1.2, 1.80741),
        (42.214, 2.5, None),
        (-112.34, 2.5, 1.618),
        (-56.301, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528423A/embodiment-3")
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
