"""Projection television lens, 82.75 mm, F/0.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 862.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0604, -1.09e-06, -2.19e-09, 1.26e-12, -2.84e-16, 2.5e-20),
    2: (0.0163, -5.49e-08, -2.02e-09, 2.42e-12, -1.02e-15, 1.65e-19),
    3: (0.0, 2.11e-06, 3.04e-10, 5.59e-13, -5.14e-16, 1.08e-19),
    4: (17.7867, 1.41e-06, -2.77e-10, 2.34e-13, -1.69e-16, 3.96e-20),
    7: (0.0, -1.15e-06, 6.63e-10, -9.35e-13, 1.11e-15, -3.98e-19),
    8: (0.4485, 2.42e-07, 1.09e-09, -1.39e-12, 1.75e-15, -5.48e-19),
    9: (0.0, -9.95e-07, -5.67e-10, 2.07e-12, -1.59e-15, 4.45e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (78.526, 7.35, 1.4924),  # 1
    (164.603, 13.43, None),
    (-284.661, 10.0, 1.4924),
    (-236.537, 4.03, None),
    (69.18, 22.0, 1.59137),  # 5
    (-1311.26, 14.53, None),
    (10000.0, 10.0, 1.4924),
    (-132.174, 25.46, None),
    (-46.797, 4.5, 1.4924),
    (-50.132, 12.6, 1.44703),  # 10
    (INF, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6768594B2/table-1")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
