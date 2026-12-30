"""Zoom lens for an instant camera, 84-217 mm, F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d15
    1: (53.567, 1.821, 149.913),
    2: (28.675, 5.277, 149.904),
    3: (7.83, 11.616, 149.941),
    4: (0.166, 16.011, 150.033),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -4.396e-06, 8.558e-09, -5.7343e-11, 3.9639e-14, 3.7415e-16, -6.1515e-19),
    12: (-1.0, -1.2049e-05, -2.2237e-08, 1.5713e-10, -6.1636e-13, -8.1341e-15, 4.1693e-17),
}  # fmt: skip


def rows(d8, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (40.5401, 2.0, 1.69401),  # 1
        (23.355, 8.45088, None),
        (367.7721, 2.0, 1.59142),
        (139.7349, 0.0133, None),
        (104.7151, 4.33358, 1.812),  # 5
        (3313.9972, 1.61359, None),
        (-88.4707, 1.0, 1.49354),
        (87.0517, d8, None),
        (23.8377, 9.0, 1.48914),
        (-27.7117, 1.0, 1.818),  # 10
        (-45.3598, 0.0, None),
        (57.3203, 3.0, 1.49354),
        (-179.9489, d13, None),
        (-109.1347, 1.20072, 1.466),
        (20.1359, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5485313A/table-9")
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
