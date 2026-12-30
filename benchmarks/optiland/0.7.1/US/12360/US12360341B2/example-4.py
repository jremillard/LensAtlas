"""Camera lens, 7 elements, 28 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.52197e-05, -7.06205e-07, 1.01999e-08, -2.76954e-10),
    13: (0.0, 9.97548e-05, -2.74503e-07, 4.0528e-08, -4.4012e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.447, 2.95, 1.854),  # 1
    (30.602, 0.7, 1.74077),
    (7.393, 2.11, None),
    (-18.01, 0.7, 1.60342),
    (56.812, 0.1, None),  # 5
    (18.661, 2.01, 1.83481),
    (-35.218, 1.22, None),
    (INF, 1.2, None),
    (34.107, 2.7, 1.6516),
    (-7.705, 0.6, 1.51823),  # 10
    (59.118, 1.19, None),
    (-14.554, 1.0, 1.9027),
    (-19.65, 15.508, None),
    (INF, 1.4, 1.51633),
    (INF, 0.699924, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12360341B2/example-4")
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
