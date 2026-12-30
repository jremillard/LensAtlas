"""Zoom lens, 7 elements, 6.67 to 18.85 mm, f/4.53 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d6, d10, d16, d18
    1: (0.35, 15.4, 12.45, -0.002063),
    2: (10.26, 3.3, 14.64, 6.5e-05),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    5: (0.4912069, 3.9208178e-05, 2.7667705e-05, -4.9563963e-05, 7.1616506e-06, -8.0528622e-07, 3.0010886e-08, 1.4064101e-08, 2.2801412e-10, -1.3713204e-10, -8.6099389e-11),
    6: (-5.5561462, 0.00016307361, -9.991095e-05, -1.6903019e-05, -8.0880629e-07, 2.2953182e-07, 1.3608465e-07, -4.7668751e-09, -2.4602899e-09, -2.9444038e-10, 4.8229839e-12),
    7: (-98.5840668, 0.00085228393, -0.0012350851, 0.00013308189, -1.8120603e-05, 7.2991718e-06, 3.7584936e-07, -3.3012359e-07, 2.3419032e-08, 0.0, 0.0),
    8: (0.4976842, 0.00045258735, 0.00051896427, -0.0005575468, 5.0146003e-05, -5.2337496e-06, 3.7703741e-06, -2.6762316e-07, -9.0003768e-08, 0.0, 0.0),
    15: (4.0948807, -0.00059417278, -0.0016108152, -0.0029546806, 0.0010591787, 8.2889684e-05, -0.00015877049, -8.6534314e-05, -8.2764803e-06, 4.9781809e-05, -1.5962419e-05),
    16: (-10.9915499, -0.00021756999, 0.0013341972, 6.7729418e-05, -0.00035289965, 8.2617933e-05, 8.9294154e-05, 8.4040112e-06, -2.1462606e-05, -6.5522234e-06, 3.7610168e-06),
}  # fmt: skip


def rows(d6, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (40.7061, 0.75, 1.80518),  # 1
        (11.0003, 2.73, None),
        (INF, 8.9, 1.7859),
        (INF, 0.05, None),
        (15.5556, 2.51, 1.58809),  # 5
        (-17.4293, d6, None),
        (-20.0619, 0.8, 1.80348),
        (6.2807, 1.06, None),
        (9.0982, 1.7, 1.92286),
        (25.2351, d10, None),  # 10
        (INF, 0.5, None),
        (5.804, 3.71, 1.84666),
        (-5.804, 0.8, 1.92286),
        (4.9013, 0.2, None),
        (5.451, 2.3, 1.51007),  # 15
        (-29.9187, d16, None),
        (INF, 0.85, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7180684B1/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
