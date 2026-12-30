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
    6: (-0.93112, -4.6266e-06, -1.14156e-09, -4.24318e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (71.9726, 3.5, 1.623),  # 1
    (40.8718, 14.4611, None),
    (81.8907, 2.6, 1.6584),
    (32.2442, 8.408, None),
    (41.8584, 3.5, 1.5305),  # 5
    (18.4308, 110.0, None),
    (124.38, 4.184, 1.7859),
    (-200.246, 6.0929, None),
    (41.5081, 3.5495, 1.713),
    (89.2035, 23.3797, None),  # 10
    (INF, 0.1693, None),
    (-422.122, 1.0, 1.8061),
    (26.5122, 0.4, None),
    (35.4377, 2.5143, 1.4875),
    (-94.2343, 27.6287, None),  # 15
    (190.474, 1.2, 1.8061),
    (25.9367, 7.9998, 1.4875),
    (-50.6901, 0.2, None),
    (33.9322, 8.3744, 1.497),
    (-49.3424, 4.8284, None),  # 20
    (INF, 24.0, 1.5168),
    (INF, 3.5, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-6")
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
