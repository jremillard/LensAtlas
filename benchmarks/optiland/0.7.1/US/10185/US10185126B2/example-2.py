"""Camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-3.814743, -0.003692, 0.000836, -0.000229, 1.7e-05),
    15: (-29.576662, -0.013405, 0.002777, -0.00039, 2.1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.0, 0.7, 1.772),  # 1
    (3.3, 1.76, None),
    (14.96, 0.49, 1.516),
    (2.99, 1.85, None),
    (-5.17, 2.53, 1.804),  # 5
    (-8.51, 0.15, None),
    (6.03, 2.1, 1.749),
    (-19.99, 0.63, None),
    (INF, 1.24, None),
    (4.51, 2.2, 1.612),  # 10
    (-3.0, 0.0, None),
    (-3.0, 0.5, 1.805),
    (8.77, 0.7, None),
    (4.76, 2.22, 1.618),
    (-6.23, 1.0, None),  # 15
    (INF, 0.8, 1.516),
    (INF, 1.07, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10185126B2/example-2")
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
