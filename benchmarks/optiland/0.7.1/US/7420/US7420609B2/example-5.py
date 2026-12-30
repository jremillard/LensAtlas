"""Miniature camera lens, 3 elements, 5.4 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.26753, -0.0046361, -0.00049761, 2.6586e-05, -0.00016109, 2.0081e-05),
    2: (-48.7757, -0.008773, 0.00032454, -0.0012938, 0.00032365, 0.0),
    4: (0.67772, 0.00025747, -0.0030729, -0.002491, 0.010149, 0.0),
    5: (-3.00181, -0.085716, 0.033917, -0.016257, 0.0042328, -0.00033895),
    6: (-0.01, -0.0033966, -0.0063825, 0.002082, -0.00028069, 9.1149e-06),
    7: (-10.0205, -0.025342, 0.0034206, -0.00051788, 4.8143e-05, -2.6877e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.085, 1.3, 1.58913),  # 1
    (-40.78, 0.4, None),
    (INF, 1.16, None),
    (-1.807, 1.46, 1.5318),
    (-1.144, 0.1, None),  # 5
    (7.351, 0.85, 1.583),
    (1.858, 0.8, None),
    (INF, 0.3, 1.51633),
    (INF, 0.2, None),
    (INF, 0.3, 1.51633),  # 10
    (INF, 1.09689, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7420609B2/example-5")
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
