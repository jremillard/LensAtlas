"""Camera lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (1.48513, 0.000841675, -1.49256e-05, -9.06009e-07, 2.17199e-07),
    7: (-22.83279, 0.00160789, 3.82592e-05, -8.14326e-06, 7.33927e-07),
    10: (-2.30459, -0.000333815, 1.72409e-06, -1.6852e-06, -6.31141e-08),
    11: (-0.74771, -0.000141737, -4.05869e-05, 2.94111e-06, -2.53797e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.959, 3.5, 1.8061),  # 1
    (3.168, 2.49, None),
    (-4.79, 1.48, 1.804),
    (-6.607, 0.1, None),
    (INF, 1.26, None),  # 5
    (8.799, 1.8, 1.60311),
    (15.688, 0.3, None),
    (11.925, 1.29, 1.95906),
    (7.154, 0.23, None),
    (7.17, 3.41, 1.618),  # 10
    (-6.34, 9.69, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
