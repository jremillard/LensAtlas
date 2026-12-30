"""Projection television lens, 72.64 mm, F/0.9. Optiland 0.7.1.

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
DISTANCE = 861.545  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.4815, -1.28e-06, -2.25e-09, 1.31e-12, -2.54e-16, 1.4e-20),
    2: (-6.4786, -1.8e-07, -1.82e-09, 2.36e-12, -1.05e-15, 1.81e-19),
    3: (2.6565, 2.1e-06, 4.03e-10, 5.13e-13, -5.75e-16, 1.31e-19),
    4: (18.6621, 1.4e-06, -2.81e-10, 2.35e-13, -1.67e-16, 3.89e-20),
    7: (-1220000000000.0, -1.25e-06, 5.22e-10, -1.23e-12, 1.07e-15, -2.78e-19),
    8: (4.0747, -7.31e-08, 1.25e-09, -1.95e-12, 1.67e-15, -4.27e-19),
    9: (0.0862, -1.25e-06, -3.79e-10, 1.88e-12, -1.31e-15, 3.04e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (83.433, 7.35, 1.4924),  # 1
    (164.575, 11.785, None),
    (-277.03, 10.0, 1.4924),
    (-224.449, 3.032, None),
    (76.145, 22.0, 1.59137),  # 5
    (-447.756, 16.951, None),
    (209.361, 10.0, 1.4924),
    (-123.88, 26.138, None),
    (-46.345, 4.5, 1.4924),
    (-50.132, 12.6, 1.44703),  # 10
    (INF, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6768594B2/table-4")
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
