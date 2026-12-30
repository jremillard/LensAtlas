"""Miniature camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2626, -0.03537, -0.4638, 2.01, -3.185, -9.518, 34.42, -35.61, 9.604, 2.944),
    4: (6.205, 0.009448, -0.2448, 2.828, -11.71, 1.334, 54.92, 13.66, -30.19, -327.1),
    5: (-35.95, -0.4986, 0.4747, -6.496, 8.956, 17.09, -59.82, -29.28, -78.29, -239.5),
    8: (-1000.0, 0.07714, -0.1096, 0.04982, 0.0001557, -0.008714, -0.001259, 0.001202, 0.0002678, -8.898e-05),
    9: (-2.494, 0.143, -0.02416, -0.004832, 0.0008509, 0.0006818, -0.0001263, 0.0, 0.0, 0.0),
    12: (-1000.0, 0.1857, -0.3212, 0.1556, -0.01705, -0.005055, 0.0004659, 0.0002479, 2.593e-05, -1.654e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.926, 0.35, 1.507),  # 1
    (INF, 0.385, 1.587),
    (INF, 0.092, 1.574),
    (5.0, 0.4, None),
    (-4.704, 0.224, 1.574),  # 5
    (INF, 0.797, 1.587),
    (INF, 0.231, 1.574),
    (-215.669, 0.16, None),
    (-1.863, 0.05, 1.574),
    (INF, 0.3, 1.587),  # 10
    (INF, 0.13, 1.574),
    (6.849, 0.058, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8000037B2/table-1")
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
