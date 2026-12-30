"""Projection lens for a television tube, 73.6 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 648.748  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.57018e-06, -2.69343e-10, -1.12621e-13, 1.11875e-16),
    2: (0.0, -6.00364e-07, 7.72052e-11, 8.31872e-14, -4.85944e-17),
    3: (0.0, 5.30187e-06, -3.36652e-09, 2.5442e-13, 1.62868e-16),
    4: (0.0, 5.53483e-06, -4.23425e-09, 8.73632e-13, 1.64097e-16),
    7: (0.0, -1.63531e-06, 1.00133e-09, -1.89549e-12, 1.40836e-15),
    8: (0.0, -1.03979e-06, 2.16877e-09, -2.95327e-12, 1.802828e-15),
    10: (0.0, -2.73433e-06, -6.9669e-10, 1.69059e-12, -9.69289e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (86.2652, 6.7, 1.49193),  # 1
    (200.0, 12.918, None),
    (-79.3914, 3.5, 1.49193),
    (-122.7043, 3.278, None),
    (81.3717, 21.6, 1.58913),  # 5
    (-113.2159, 14.035, None),
    (-150.1902, 6.902, 1.49133),
    (-69.2083, 34.577, None),
    (-47.7897, 3.2, 1.4908),
    (-44.0, 8.0, 1.43828),  # 10
    (INF, 14.1, 1.55206),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5357373A/example-3")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
