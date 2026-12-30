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
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00124453, -5.33709e-05, -7.01251e-06, 0.0),
    7: (0.0, -0.00137552, -8.95013e-05, -1.04995e-06, 0.0),
    10: (-1.53582, 0.00113863, -6.70883e-05, 7.97516e-07, 1.40271e-07),
    11: (1.0, 0.00148221, -1.95814e-06, -2.08877e-06, 1.8425e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.813, 1.2, 1.51633),  # 1
    (3.299, 2.66, None),
    (-4.561, 4.18, 1.804),
    (-6.58, 0.2, None),
    (INF, 0.1, None),  # 5
    (14.328, 2.2, 1.603),
    (-23.391, 0.5, None),
    (10.22, 2.46, 1.95906),
    (5.239, 0.1, None),
    (5.054, 3.04, 1.48749),  # 10
    (-7.832, 6.85, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-7")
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
