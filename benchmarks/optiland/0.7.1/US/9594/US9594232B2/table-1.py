"""Camera lens, 6 elements, 11.9 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.6  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-9.61, 0.0012, -9.595e-05, 6.236e-06, -3.756e-07, 1.425e-08, 0.0),
    2: (0.0, -0.000854, -4.1834e-05, 1.7561e-05, -1.3581e-06, 3.62e-08, 0.0),
    3: (-44.74554, 0.001193, -9.144e-05, 6.472e-06, -4.15e-07, -1.2525e-08, 0.0),
    4: (2.981823, 0.001234, -6.816e-05, -3.177e-06, 2.98e-08, 1.719e-09, 0.0),
    5: (0.0, -0.001038, -2.47e-05, 3.5952e-06, -2.063e-07, 3.568e-09, 0.0),
    6: (-10.5108, -0.00303, 0.0001286, -8.939e-06, 3.2e-07, -6.6e-09, 0.0),
    7: (-1.021439, -0.0009023, 4.1594e-05, -2.4416e-07, -6.682e-09, -8.021e-10, 0.0),
    8: (-5.519108, 0.002447086, -0.00012675082, 8.0085112e-06, -2.1787441e-07, 1.8467446e-09, 0.0),
    9: (-3.885656, 0.0003165, -0.0001261, 1.1283e-05, -6.9186e-07, 1.8303e-08, -1.866e-10),
    10: (-6.748573, -0.001632, -0.00014, 2.298e-05, -1.294e-06, 2.536e-08, -3.213e-11),
    11: (0.0, -0.0055, -0.000169, 4.7655e-05, -3.2e-06, 9.046e-08, -8.894e-10),
    12: (-7.198051, -0.00434, 0.0002174, -7.4581e-06, 1.324e-07, -1.03253e-09, 1.2604e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.538, 1.17, 1.85),  # 1
    (13.616, 0.64, None),
    (-37.808, 0.45, 1.61),
    (10.837, 0.2, None),
    (8.223, 2.89, 1.535),  # 5
    (-6.619, 0.1, None),
    (7.736, 1.37, 1.64),
    (4.735, 2.67, None),
    (-27.026, 2.44, 1.535),
    (-3.136, 0.27, None),  # 10
    (-93.453, 0.95, 1.535),
    (2.897, 1.05, None),
    (INF, 0.3, 1.5233),
    (INF, 0.4, None),
    (INF, 0.5, 1.5167),  # 15
    (INF, 1.2, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9594232B2/table-1")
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
