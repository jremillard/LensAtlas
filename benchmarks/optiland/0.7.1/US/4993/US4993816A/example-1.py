"""Projection television lens, 6 lenses, F/0.99, f = 82.577 mm. Optiland 0.7.1.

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
DISTANCE = 980.63  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.165e-06, 1.537e-09, -2.964e-12, 9.118e-16),
    4: (0.0, -1.885e-07, 1.777e-09, -2.939e-12, 9.841e-16),
    11: (-1.0, 4.343e-07, -3.192e-09, 1.86e-12, -7.189e-16),
    12: (-0.5, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (92.93, 16.25, 1.639),  # 1
    (815.72, 1.0, None),
    (63.43, 6.0, 1.492),
    (87.86, 6.54, None),
    (409.75, 4.0, 1.728),  # 5
    (76.16, 13.17, None),
    (89.42, 20.5, 1.589),
    (-95.11, 11.88, None),
    (-211.89, 8.5, 1.517),
    (-83.9, 31.12, None),  # 10
    (-30.66, 3.2, 1.491),
    (-35.5, 5.0, 1.438),
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993816A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
