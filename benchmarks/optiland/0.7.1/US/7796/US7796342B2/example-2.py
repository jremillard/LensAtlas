"""Capsule endoscope objective, 4 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it
DISTANCE = 16.957  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.0011806, 0.00060847, 0.00011648, 1.1526e-05, -3.1849e-07, -5.5674e-07, -1.9003e-07, -4.4059e-08, -6.254e-09, 3.8526e-10, 6.0256e-10, 1.8528e-10, 1.0491e-11, -3.7667e-12, -6.3129e-13, -1.3027e-13, -2.5007e-15, 3.8559e-15),
    4: (-1.0, 0.030189, 0.029023, -0.0011704, -0.0001145, 0.0038652, 0.0045996, 0.0032054, 0.0015331, 0.00044516, -5.1892e-05, -0.0002061, -0.00021831, -0.00019444, -3.3983e-05, -2.3424e-07, -1.2454e-07, 0.0, 3.9978e-20),
    10: (-1.0, 0.0062958, -0.006049, 0.0038647, 0.0013835, 9.1107e-05, -0.00012677, -7.7351e-05, -2.3361e-05, -8.6265e-08, 5.3226e-06, 4.332e-06, 2.3286e-06, 8.4037e-07, 3.8252e-08, -2.8889e-07, -3.6116e-07, -1.7141e-08, 0.0),
    11: (-1.0, 0.040413, 0.011306, 0.0028963, 0.0016035, 0.0009461, 0.00040676, 9.5714e-05, -3.5343e-05, -6.5696e-05, -5.5364e-05, -3.5172e-05, -1.7641e-05, -5.8258e-06, 8.5904e-07, 3.9596e-06, 1.5778e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.2579, 1.4971, 1.575),  # 1
    (8.7517, 5.8627, None),
    (21.0846, 1.1291, 1.53039),
    (1.2635, 1.2642, None),
    (INF, 0.3829, None),  # 5
    (-21.3026, 2.1301, 1.804),
    (-3.0244, 0.1873, None),
    (7.5453, 1.4255, 1.804),
    (-7.1995, 0.1865, None),
    (2.6921, 1.5813, 1.53039),  # 10
    (-4.0858, 0.1871, None),
    (INF, 1.0199, 1.5592),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7796342B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
