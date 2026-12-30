"""Projection television lens, 100 mm F/1.05, example 3. Optiland 0.7.1.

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
DISTANCE = 950.9437  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0026208, -2.2078e-07, 1.1738e-10, -7.0595e-14, -5.2317e-20, 5.7586e-21, -6.0807e-25, -9.8529e-29),
    5: (0.0, -0.011508, -3.8763e-06, 9.377e-09, -1.1151e-11, 4.5873e-15, 7.807e-19, -8.2634e-22, 7.6309e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (144.076, 18.1, 1.491),  # 1
    (INF, 61.8, None),
    (119.539, 15.8, 1.62),
    (-150.091, 36.8, None),
    (INF, 9.1, 1.491),  # 5
    (INF, 13.40252, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4577935A/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
print(json.dumps(out))
