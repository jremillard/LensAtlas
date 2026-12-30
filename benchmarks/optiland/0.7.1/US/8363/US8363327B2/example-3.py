"""Projection lens, 4 elements, 9.788 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.49  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.10322, 0.0042786, 5.2221e-05, -3.3462e-06, 6.404e-07, 3.655e-09),
    2: (0.021622, 0.0047757, -0.00013994, 1.6883e-05, -1.1131e-06, 4.6044e-08),
    6: (2.851412, -0.00066591, -0.00066794, 8.9464e-05, -5.1307e-06, 1.0167e-08),
    7: (-0.02162809, -0.0092097, -0.00064783, 1.9084e-05, 8.4116e-06, -2.8232e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.776516, 3.482329, 1.525279),  # 1
    (-4.446563, 0.1, None),
    (INF, 0.1, None),
    (6.00666, 2.598185, 1.772626),
    (-25.4669, 0.1, None),  # 5
    (10.35014, 0.960749, 1.631919),
    (2.713581, 7.12426, None),
    (7.651979, 3.166515, 1.601346),
    (100.0, 0.390549, None),
    (INF, 0.4, 1.508469),  # 10
    (INF, 0.306, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8363327B2/example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
