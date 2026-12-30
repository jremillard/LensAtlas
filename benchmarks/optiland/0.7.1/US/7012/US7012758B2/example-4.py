"""Wide-angle projection lens for a mirror chip, 10.44 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.93299, -5.21374e-06, -1.12467e-09, -4.6773e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (70.2302, 3.5, 1.623),  # 1
    (41.0896, 15.9878, None),
    (84.6628, 2.6, 1.6584),
    (31.6285, 8.753, None),
    (41.3329, 3.5, 1.5305),  # 5
    (18.0126, 99.0, None),
    (134.39, 4.4316, 1.7859),
    (-178.52, 12.1133, None),
    (39.6894, 3.5603, 1.713),
    (93.6416, 21.5511, None),  # 10
    (INF, 0.8331, None),
    (-184.376, 1.0, 1.8061),
    (27.242, 0.4, None),
    (39.9182, 2.4054, 1.4875),
    (-73.9432, 24.6519, None),  # 15
    (151.319, 1.2, 1.8061),
    (26.0306, 8.0447, 1.4875),
    (-48.9676, 0.2, None),
    (34.1181, 8.4513, 1.497),
    (-48.5971, 4.8284, None),  # 20
    (INF, 24.0, 1.5168),
    (INF, 3.5, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-4")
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
