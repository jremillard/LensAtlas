"""Document scanner lens, 6 elements, 26.317 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 282.84  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.26276e-05, -4.93956e-07, -8.99926e-08, 4.04208e-10),
    12: (0.0, 9.89461e-06, -3.55677e-07, 9.11556e-10, -6.0613e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.072, 2.724, 1.6779),  # 1
    (37.509, 1.5, 1.8503),
    (10.075, 0.251, None),
    (INF, 0.5, None),
    (-21.891, 1.5, 1.5481),  # 5
    (-142.74, 0.1, None),
    (24.063, 3.455, 1.6031),
    (-7.249, 0.384, None),
    (-6.258, 1.5, 1.5182),
    (-18.618, 21.0, None),  # 10
    (-19.773, 2.0, 1.5286),
    (232.728, 0.799, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8885232B2/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
