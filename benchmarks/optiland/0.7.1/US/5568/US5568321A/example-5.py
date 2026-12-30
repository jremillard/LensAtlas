"""Zoom lens for a camera, 13 elements, 36.29 to 193.26 mm, f/5.4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24
    1: (1.38, 19.51, 7.78, 41.1217),
    2: (22.88, 1.09, 4.74, 71.0205),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, 1.87375e-05, -2.51628e-08, -3.22516e-10),
}  # fmt: skip


def rows(d5, d13, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (73.795, 2.1, 1.84666),  # 1
        (41.694, 7.75, 1.60311),
        (-514.247, 0.12, None),
        (33.173, 5.6, 1.48749),
        (132.582, d5, None),  # 5
        (149.808, 1.2, 1.804),
        (13.669, 4.54, None),
        (-45.17, 1.15, 1.83481),
        (67.369, 0.37, None),
        (24.538, 5.05, 1.84666),  # 10
        (-48.367, 0.53, None),
        (-27.544, 1.15, 1.7725),
        (100.068, d13, None),
        (INF, 1.0, None),
        (24.897, 2.6, 1.6516),  # 15
        (-69.784, 0.12, None),
        (20.495, 3.86, 1.48749),
        (-20.495, 1.1, 1.834),
        (38.164, d19, None),
        (56.088, 3.0, 1.58313),  # 20
        (-20.092, 4.32, None),
        (-32.691, 5.5, 1.53256),
        (-9.939, 1.3, 1.7725),
        (-151.853, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5568321A/example-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
