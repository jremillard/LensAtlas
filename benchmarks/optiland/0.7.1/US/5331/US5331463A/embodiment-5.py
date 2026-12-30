"""Zoom lens, 16 elements, 29.51 to 131 mm, f/4.5 to 8.25. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d14, d26, d31
    1: (1.46, 0.766, 4.073, 15.086, 8.916852),
    2: (1.46, 17.061, 3.798, 6.568, 33.16089),
    3: (1.46, 22.292, 3.63, 1.369, 87.10234),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    29: (0.0, 4.5142e-05, 1.5406e-07, -5.8035e-10, 4.2319e-12),
}  # fmt: skip


def rows(d4, d10, d14, d26, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (147.7015, 0.85, 1.741),  # 1
        (39.8775, 6.9732, None),
        (34.9579, 4.44, 1.53172),
        (-509.1641, d4, None),
        (-55.5614, 0.86, 1.834),  # 5
        (38.7196, 0.3489, None),
        (45.0582, 3.61, 1.65844),
        (-134.9701, 0.12, None),
        (36.387, 4.46, 1.50137),
        (-55.529, d10, None),  # 10
        (-74.3691, 0.55, 1.7859),
        (15.5103, 0.7341, None),
        (24.6834, 2.66, 1.7847),
        (-63.3984, d14, None),
        (-13.9591, 0.9163, 1.6583),  # 15
        (-16.2221, 4.3715, None),
        (INF, 3.308, None),
        (-77.7267, 1.71, 1.6668),
        (-56.344, 0.14, None),
        (-322.6649, 2.33, 1.50137),  # 20
        (-24.8971, 0.12, None),
        (74.2271, 0.53, 1.80518),
        (17.1956, 5.1, 1.60311),
        (-24.418, 1.049, None),
        (-20.8299, 0.88, 1.7725),  # 25
        (-22.2142, d26, None),
        (-50.1298, 3.2, 1.78472),
        (-21.5995, 2.3876, None),
        (-14.9318, 0.45, 1.52492),
        (-15.1591, 1.19, 1.7725),  # 30
        (52.787, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5331463A/embodiment-5")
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
