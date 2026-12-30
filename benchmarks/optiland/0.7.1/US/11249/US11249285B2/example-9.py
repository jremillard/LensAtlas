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
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.000308, -4.72e-06, -1.05e-06, 0.0),
    7: (0.0, 0.00202, -0.000106, 2.77e-06, 0.0),
    10: (0.91818, 0.00185, -0.00028, 8.43e-06, -1.15e-06),
    11: (3.2362, 0.00321, -4.49e-05, 9.68e-07, -9.45e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.102, 1.2, 1.51633),  # 1
    (4.408, 7.57, None),
    (-5.148, 3.5, 1.51633),
    (-6.461, 0.1, None),
    (INF, 0.1, None),  # 5
    (5.552, 2.47, 1.6779),
    (-11.812, 0.24, None),
    (12.224, 0.86, 1.95906),
    (5.292, 1.06, None),
    (7.0, 3.5, 1.497),  # 10
    (7.993, 2.68, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-9")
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
