"""Projection television lens, 6 lenses, F/0.99, f = 82.433 mm. Optiland 0.7.1.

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
DISTANCE = 980.77  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.105e-06, 6.642e-10, -2.522e-12, 8.587e-16),
    4: (0.0, 2.228e-07, 2.061e-10, -1.937e-12, 7.969e-16),
    11: (-1.0, 8.443e-07, -2.894e-09, 1.602e-12, -9.741e-16),
    12: (-0.5, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (86.07, 17.01, 1.639),  # 1
    (547.76, 2.31, None),
    (62.26, 8.24, 1.492),
    (106.7, 4.13, None),
    (302.46, 3.0, 1.728),  # 5
    (60.51, 12.64, None),
    (87.21, 19.03, 1.589),
    (-91.57, 11.65, None),
    (-134.1, 8.97, 1.517),
    (-67.43, 30.77, None),  # 10
    (-29.94, 3.2, 1.491),
    (-35.5, 5.0, 1.438),
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993816A/example-3")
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
