"""Miniature camera lens, 6 elements, 2.88 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -0.048566, 0.061468, 0.89899, -3.4143, 4.5956, -2.2532),
    2: (0.0, -0.50425, 1.3496, -1.9909, 0.6391, 0.66949, -0.34243),
    4: (-9.1849, -0.26385, 0.90015, -1.5989, -1.0901, 6.4187, -6.2394),
    5: (-5.573, -0.15591, 0.23442, -0.54893, 0.5609, -0.45417, 0.11753),
    6: (-2.1551, -0.15091, 0.02246, -0.053929, -0.16749, 0.166, -0.035363),
    7: (-1.0379, -0.0073607, -0.16557, -0.010216, -0.0092205, 0.082787, -0.04364),
    8: (-1.4291, 0.46545, -0.79975, 1.091, -1.011, 0.56728, -0.14695),
    9: (1.4928, 0.15909, -0.21981, 0.33885, -0.26152, 0.099755, -0.015421),
    10: (-17.928, -0.16311, 0.18828, -0.10795, 0.016687, 0.0070809, -0.0020493),
    11: (-4.4893, -0.054798, -0.0064161, 0.11093, -0.085048, 0.025654, -0.0027694),
    12: (-50.0, -0.093661, 0.040192, -0.0083267, 0.00038568, 0.00017023, -2.1587e-05),
    13: (-4.6155, -0.0703, 0.027016, -0.0074173, 0.0011647, -9.6559e-05, 3.3022e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.503, 0.3, 1.544),  # 1
    (3.027, 0.05, None),
    (INF, 0.03, None),
    (1.451, 0.423, 1.544),
    (1.874, 0.181, None),  # 5
    (3.092, 0.647, 1.544),
    (-4.562, 0.114, None),
    (-1.139, 0.297, 1.64),
    (-3.448, 0.053, None),
    (3.294, 0.847, 1.544),  # 10
    (-0.789, 0.045, None),
    (4.479, 0.438, 1.544),
    (0.641, 0.7, None),
    (INF, 0.3, 1.517),
    (INF, 0.3, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8743477B2/embodiment-4")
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
