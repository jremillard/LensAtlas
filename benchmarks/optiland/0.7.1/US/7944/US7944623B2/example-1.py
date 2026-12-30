"""Projection lens, 13 elements, 7.158 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.77, 3.92e-06, -6.11e-09, 7.11e-12, -4.44e-15, 1.53e-18, -2.16e-22),
    2: (-1.16, 1e-05, -9.76e-09, -1.68e-12, -2.83e-15, 5.99e-18, -2.03e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (57.1506, 5.481546, 1.491756),  # 1
    (19.36111, 13.63087, None),
    (38.78057, 3.304252, 1.693186),
    (18.77268, 17.83565, None),
    (-65.7136, 1.601909, 1.810747),  # 5
    (25.06597, 17.24127, None),
    (56.48923, 1.600779, 1.846047),
    (25.50005, 12.45584, 1.687334),
    (-84.9628, 0.12708, None),
    (27.43156, 9.539539, 1.54573),  # 10
    (-220.912, 1.427697, None),
    (23.56202, 1.6, 1.804001),
    (14.47354, 2.660639, None),
    (22.18387, 3.708987, 1.64826),
    (43.90591, 5.571267, None),  # 15
    (34.04832, 4.661462, 1.512587),
    (-15.7668, 2.767975, 1.804),
    (17.93661, 7.2, 1.497088),
    (-23.7872, 0.1, None),
    (INF, 0.281594, None),  # 20
    (37.69937, 1.6, 1.832924),
    (16.28095, 5.118393, 1.497001),
    (-19.2928, 21.5, None),
    (INF, 3.0, 1.48749),
    (INF, 0.483, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7944623B2/example-1")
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
