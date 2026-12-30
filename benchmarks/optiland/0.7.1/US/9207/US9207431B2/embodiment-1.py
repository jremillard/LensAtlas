"""Miniature camera lens, 6 elements, 6.45 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.0791, -0.00016, -0.000518, 0.000334, -0.000132, 0.0, 0.0),
    2: (-99.0, -0.0087, 0.00614, -0.00185, -0.000144, 6.65e-05, 0.0),
    3: (-8.8, -0.0275, 0.0168, -0.00555, 0.000351, 0.000101, 0.0),
    4: (0.0, -0.0343, 0.016, -0.00552, 0.000717, 0.0, 0.0),
    5: (99.0, -0.0133, 0.00312, 0.00146, -0.000314, 0.0, 0.0),
    6: (-0.411, -0.00745, 0.00441, -0.000123, 0.000237, 0.0, 0.0),
    10: (-4.73, -0.0163, 0.00379, -0.000667, 8.14e-05, -3.81e-06, 0.0),
    11: (-99.0, -0.018, 0.00138, 4.7e-05, -5.26e-06, -4.5e-08, 7.44e-09),
    12: (-6.35, -0.0118, 0.00138, -0.000138, 9.07e-06, -3.74e-07, 7.36e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.048, 1.229, 1.544),  # 1
    (-47.254, 0.156, None),
    (5.723, 0.505, 1.643),
    (2.863, 0.494, None),
    (-100.0, 0.59, 1.544),  # 5
    (-5.666, 0.308, None),
    (-3.961, 0.55, 1.636),
    (-5.618, 0.199, None),
    (-7.221, 1.665, 1.544),
    (-1.615, 0.05, None),  # 10
    (-172.506, 1.001, 1.544),
    (1.563, 1.0, None),
    (INF, 0.3, 1.517),
    (INF, 0.456, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9207431B2/embodiment-1")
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
