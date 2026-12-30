"""Miniature camera lens, 4 elements, 5 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-20.0, -0.0287906, -0.010042, 0.00612642, -0.00385125, 0.0),
    3: (0.763658, 0.00365208, 0.00530203, -0.00039855, -0.000429778, 0.0),
    4: (-1.32336, -0.0273738, 0.0134013, -0.0021029, -1.0318e-05, 0.0),
    5: (-2.73406, -0.00917435, 0.00720463, 0.000225528, -0.00038211, 0.0),
    6: (13.4801, 0.0182975, -0.00373206, 0.00250792, -0.000248875, 0.0),
    7: (-3.22893, -0.0246558, 0.00492926, -0.000404466, 2.4646e-05, 1.0504e-05),
    8: (3.26782, -0.0493107, 0.00812659, -0.000939729, 5.452e-05, -1.201e-06),
    9: (-4.73984, -0.0265931, 0.00460075, -0.00057451, 3.7136e-05, -9.96e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (38.1, 1.09, 1.497),
    (-2.325, 0.2, None),
    (3.045, 0.52, 1.84666),
    (1.931, 0.83, None),  # 5
    (-7.991, 1.94, 1.492),
    (-1.477, 0.29, None),
    (6.908, 0.9, 1.571),
    (1.433, 1.0, None),
    (INF, 0.1, 1.5163),  # 10
    (INF, 0.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8315000B2/example-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
