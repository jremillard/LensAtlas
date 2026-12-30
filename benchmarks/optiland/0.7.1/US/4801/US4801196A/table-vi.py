"""Wide angle projection television lens, 59.1 mm F/1.16, table VI. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.981e-08, 1.89e-11, 1.219e-14, 2.274e-18, 2.37e-22, 1.182e-25),
    2: (-5.0, 2.238e-07, 1.252e-11, 2.159e-15, 1.998e-18, 5.325e-22, -2.579e-25),
    3: (0.0, -6.941e-07, -9.361e-11, 4.423e-14, 2.426e-17, 6.12e-22, -4.893e-24),
    4: (0.01, 3.545e-07, 2.113e-10, 3.29e-15, -1.981e-16, 1.905e-19, 3.42e-22),
    5: (-1.0, 6.922e-07, -4.598e-11, 9.031e-14, -8.441e-17, -3.861e-21, -3.893e-24),
    6: (0.01, 6.657e-07, 4.229e-10, -4.867e-14, -1.235e-16, 1.87e-21, 9.654e-24),
    7: (0.01, -8.942e-07, -3.251e-10, 8.248e-14, 6.633e-17, 1.286e-20, -2.432e-24),
    8: (0.0, 1.801e-07, 3.124e-10, 1.344e-14, 1.83e-18, 1.112e-21, -1.887e-24),
    9: (-1.0, -9.686e-06, 2.1e-09, -1.94e-11, 1.882e-14, 1.225e-17, -2.295e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (642.408, 12.755, 1.491),  # 1
    (-139.861, 0.1, None),
    (1192.621, 6.243, 1.491),
    (52.068, 38.772, None),
    (47.349, 24.54, 1.491),  # 5
    (-244.468, 0.239, None),
    (137.31, 19.205, 1.491),
    (-66.802, 34.69, None),
    (-33.87, 2.0, 1.491),
    (INF, 9.541926, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4801196A/table-vi")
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
