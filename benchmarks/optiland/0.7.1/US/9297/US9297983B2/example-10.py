"""Camera lens, 7 elements, 25.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (2.33367, -0.00010755, -4.8804e-07, -4.1467e-09, -1.1084e-12, -2.7718e-13),
    13: (-0.45715, 0.00010513, 3.1308e-08, 1.3567e-09, -4.6189e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-24.638, 1.0, 1.8467),  # 1
    (-56.773, 0.1, None),
    (23.646, 1.99, 1.883),
    (-51.2484, 0.1, None),
    (INF, 5.06, None),  # 5
    (-11.21, 0.8, 1.7174),
    (22.009, 3.26, 1.883),
    (-14.557, 3.69, None),
    (-24.916, 1.1, 1.85135),
    (-34.428, 2.35, None),  # 10
    (-32.004, 3.41, 1.83481),
    (-13.2031, 4.2, None),
    (-9.0181, 1.2, 1.68893),
    (-21.6262, 6.5, None),
    (INF, 1.3, 1.5168),  # 15
    (INF, 0.675863, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9297983B2/example-10")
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
