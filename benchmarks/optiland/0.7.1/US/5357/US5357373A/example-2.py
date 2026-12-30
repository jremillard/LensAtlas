"""Projection lens for a television tube, 73.4 mm, F/1. Optiland 0.7.1.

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
    1: (0.0, -1.49191e-06, -9.86419e-10, 1.68333e-13, 3.73579e-17),
    2: (0.0, -1.29405e-06, -1.63459e-10, 7.96934e-13, -2.71788e-16),
    3: (0.0, 7.16201e-06, -1.90939e-09, 3.26236e-14, -2.520131e-17),
    4: (0.0, 7.62027e-06, -3.02943e-09, -3.79605e-14, 1.7795e-16),
    7: (0.0, -1.03445e-06, 2.00758e-10, -1.35308e-12, 7.00033e-16),
    8: (0.0, -2.08071e-07, 1.80075e-10, -9.79593e-13, 5.40602e-16),
    9: (0.0, -2.92544e-06, 6.28602e-10, 5.98399e-13, -5.26793e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (68.3943, 7.8, 1.49193),  # 1
    (180.9595, 11.242, None),
    (-57.8182, 3.5, 1.49193),
    (-75.1551, 4.47, None),
    (74.5222, 21.5, 1.5168),  # 5
    (-113.1888, 14.799, None),
    (-222.4125, 7.8, 1.49133),
    (-78.4494, 28.991, None),
    (-42.6087, 3.2, 1.4908),
    (-43.3, 8.0, 1.43828),  # 10
    (INF, 14.1, 1.55206),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5357373A/example-2")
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
