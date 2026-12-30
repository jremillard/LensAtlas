"""Projection lens for a television tube, 144.8 mm, F/1.34. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.326, -1.095e-07, -2.939e-12, -5.11e-16, -5.232e-21),
    4: (-5.183, -3.706e-08, 2.728e-12, 5.544e-16, -9.772e-20),
    5: (-5.599, -2.206e-06, 5.295e-10, -9.31e-14, 6.095e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (206.94, 14.75, 1.492),  # 1
    (INF, 101.6, None),
    (133.35, 26.92, 1.492),
    (-168.93, 90.82, None),
    (-59.54, 4.0, 1.492),  # 5
    (INF, 10.0, None),
    (INF, 10.0, 1.522),
    (INF, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348081A/table-10")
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
