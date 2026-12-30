"""Camera lens, 4 elements, 4.44 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    4: (-0.1576822628, -0.001520154484, 0.00266251975, -0.0009758866928, -0.0009519067904, 0.001245454952, -0.0005159403747, 9.677178223e-05, -6.158874156e-06),
    5: (-2.733952824, 9.823966293e-05, 0.0003370229172, 0.001893714011, 0.0002972914701, -0.001431260743, 0.0009742702943, -0.0002866958559, 3.596274216e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-200.0, 0.9, 1.58913),  # 1
    (3.0356, 5.027, None),
    (INF, 0.234, None),
    (5.8064, 3.0, 1.864),
    (-7.0066, 0.578, None),  # 5
    (-12.6813, 0.761, 1.92286),
    (6.1165, 0.217, None),
    (9.388, 2.0, 1.62299),
    (-6.4585, 5.847, None),
    (INF, 0.45, 1.5168),  # 10
    (INF, 0.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8508862B2/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
