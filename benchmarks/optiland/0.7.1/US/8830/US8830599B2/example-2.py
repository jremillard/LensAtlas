"""Camera lens, 9 elements, 18.3 mm, f/2.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.91  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.583, 7.816e-05, 7.063e-07, 1.411e-08, -2.787e-10, 4.589e-12),
    16: (0.0, 8.436e-05, -1.864e-07, 1.048e-08, -9.852e-11, 3.891e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.9, 1.2, 1.5891),  # 1
    (9.52, 4.8, None),
    (-20.2, 0.8, 1.497),
    (INF, 0.1, None),
    (24.32, 3.2, 1.883),  # 5
    (-19.09, 0.8, 1.8081),
    (-76.21, 2.2, None),
    (INF, 4.4, None),
    (20.39, 4.3, 1.883),
    (-14.29, 0.8, 1.5955),  # 10
    (29.0, 3.4, None),
    (-13.24, 0.8, 1.8081),
    (46.53, 3.6, 1.883),
    (-23.6, 0.1, None),
    (-144.22, 2.1, 1.854),  # 15
    (-26.9, 12.8, None),
    (INF, 2.5, 1.5168),
    (INF, 0.412609, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8830599B2/example-2")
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
