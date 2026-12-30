"""Projection television lens, 6 lenses, F/0.99, f = 82.429 mm. Optiland 0.7.1.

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
DISTANCE = 977.49  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -9.811e-07, 6.449e-10, -2.587e-12, 8.615e-16),
    4: (0.0, 1.696e-07, -7.44e-11, -1.793e-12, 7.065e-16),
    11: (-1.0, -1.711e-07, -2.031e-09, 1.448e-12, -7.534e-16),
    12: (-0.5, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (115.87, 9.74, 1.638),  # 1
    (297.3, 7.33, None),
    (63.75, 8.02, 1.492),
    (114.42, 6.83, None),
    (246.97, 3.0, 1.728),  # 5
    (72.66, 9.73, None),
    (83.66, 17.76, 1.589),
    (-117.84, 17.07, None),
    (-775.71, 9.41, 1.517),
    (-86.44, 32.84, None),  # 10
    (-29.94, 3.2, 1.491),
    (-35.5, 5.0, 1.438),
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993816A/example-2")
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
