"""Projection television lens with a thin correction lens, 6 lenses, f = 168 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.401e-07, -2.852e-11, -8.694e-16, -1.983e-19, 4.7e-23, -3.071e-27),
    2: (0.0, -1.956e-07, -2.302e-11, 1.56e-15, -6.804e-19, 1.246e-22, -8.422e-27),
    9: (0.0, 2.561e-07, -4.838e-11, 4.407e-16, 2.616e-18, 1.979e-21, -5.595e-25),
    10: (0.0, 4.413e-07, -1.366e-10, 1.1e-13, -6.114e-17, 2.027e-20, -2.456e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (258.727, 21.7, 1.491),  # 1
    (-1207.846, 47.75, None),
    (-329.768, 7.4, 1.673),
    (137.72, 0.74, None),
    (142.596, 30.0, 1.589),  # 5
    (-277.752, 0.25, None),
    (133.119, 32.4, 1.517),
    (-253.948, 57.49, None),
    (396.343, 10.0, 1.491),
    (479.403, 31.4, None),  # 10
    (-69.734, 4.76, 1.491),
    (INF, 16.27048, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4900139A/table-3")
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
