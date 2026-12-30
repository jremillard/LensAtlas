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
    6: (0.0, -0.001207, -6.146e-05, -7.671e-06, 0.0),
    7: (0.0, -0.001385, -0.0001073, -1.202e-06, 0.0),
    10: (-1.73639, 0.0009737, -7.436e-05, 2.054e-07, 1.624e-07),
    11: (1.0, 0.001533, 3.287e-06, -3.701e-07, -7.522e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.846, 1.2, 1.51633),  # 1
    (3.225, 2.51, None),
    (-4.398, 4.18, 1.804),
    (-6.305, 0.1, None),
    (INF, 0.1, None),  # 5
    (13.375, 1.97, 1.603),
    (-42.256, 0.14, None),
    (11.047, 2.93, 1.95906),
    (5.408, 0.1, None),
    (5.049, 3.24, 1.48749),  # 10
    (-6.798, 7.02, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-12")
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
