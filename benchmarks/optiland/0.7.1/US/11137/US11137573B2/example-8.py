"""Dot projector lens, 3 lenses, 3.57 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-20.8263, 0.78499, -1.0106, 2.7814, -5.0633, 7.5914, -41.043, 65.116),
    2: (-6.6628, 0.97041, -0.04713, 5.4882, -46.017, 293.1, -1128.2, 1496.4),
    3: (-99.0, -0.14075, -0.0576, -5.0503, 41.943, -192.23, 464.47, -483.65),
    4: (50.0, 0.44525, -1.3057, 2.4192, -2.5876, 0.79885, 0.60701, -0.33933),
    5: (-20.3684, -0.00749, 0.001079, 0.046866, -0.01817, -0.01764, 0.011582, -0.00201),
    6: (-0.0456, 0.018257, -0.00055, 0.003564, 0.003035, -0.00135, 0.000727, 0.000403),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4043, 0.6748, 1.53),  # 1
    (0.8395, 0.4667, None),
    (134.3729, 0.4221, 1.53),
    (-18.3366, 0.3987, None),
    (-2.4465, 0.9877, 1.81),  # 5
    (-1.3813, 0.05, None),
    (INF, 500.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11137573B2/example-8")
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
