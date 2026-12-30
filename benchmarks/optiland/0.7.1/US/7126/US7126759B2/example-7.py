"""Zoom lens, 14 elements, 17.55 to 52.7 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d12, d18, d25
    1: (42.2967, 1.35, 14.9747, 38.59997),
    2: (12.655, 15.8828, 9.1292, 42.38029),
    3: (1.75, 26.9772, 2.9945, 50.7536),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 4.0515e-06, 1.8073e-10, 8.7562e-12, -1.3557e-14, 9.7404e-18),
    6: (0.0, -1.7303e-06, 6.5544e-10, 9.4494e-13, 0.0, 0.0),
    11: (0.0, 1.8401e-06, -2.1686e-10, 1.0549e-12, -2.048e-15, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (75.2416, 2.5, 1.744429),  # 1
        (24.4203, 22.9869, None),
        (-73.2333, 1.3, 1.49782),
        (67.4284, 3.802, 1.80518),
        (191.7932, d5, None),  # 5
        (124.3238, 5.0, 1.6779),
        (-96.4073, 0.1, None),
        (73.8388, 1.0, 1.84666),
        (28.7333, 5.2894, 1.618),
        (214.2545, 5.391, None),  # 10
        (50.1522, 5.3179, 1.744429),
        (-423.1456, d12, None),
        (INF, 1.2, None),
        (386.2371, 3.9848, 1.84666),
        (-24.4665, 1.0, 1.804),  # 15
        (135.0147, 1.9, None),
        (-33.8942, 1.0, 1.804),
        (102.3985, d18, None),
        (-295.8454, 5.0, 1.618),
        (-29.594, 0.1, None),  # 20
        (251.4924, 3.0, 1.618),
        (-69.5799, 0.1, None),
        (48.1915, 5.0395, 1.49782),
        (-33.1614, 1.0, 1.84666),
        (1010.0399, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126759B2/example-7")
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
