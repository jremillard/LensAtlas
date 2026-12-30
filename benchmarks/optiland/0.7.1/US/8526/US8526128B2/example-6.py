"""Camera lens, 9 elements, 16.5 mm, f/2.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-0.562, 9.683e-05, 1.527e-06, 9.114e-09, 2.182e-11, 4.684e-12, 0.0, 0.0, 0.0),
    18: (1.983, 0.000114, -2.788e-07, 1.672e-08, -2.084e-10, 9.983e-13, 4.464e-15, -6.342e-17, 1.7e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.37, 0.9, 1.4875),  # 1
    (7.38, 6.19, None),
    (-17.41, 1.09, 1.72),
    (-71.59, 0.1, None),
    (27.5, 2.82, 1.883),  # 5
    (-18.41, 0.16, None),
    (-16.65, 0.8, 1.8467),
    (-30.89, 2.15, None),
    (INF, 4.99, None),
    (19.96, 3.54, 1.883),  # 10
    (-22.52, 0.1, None),
    (-36.72, 0.8, 1.5927),
    (25.84, 2.88, None),
    (-13.25, 0.8, 1.8467),
    (33.34, 3.3, 1.883),  # 15
    (-28.69, 0.1, None),
    (-856.38, 2.32, 1.864),
    (-25.13, 13.3, None),
    (INF, 2.5, 1.5168),
    (INF, 0.470617, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-6")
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
