"""Document scanner lens of 4 elements, 41.00 mm, f/4.40, example 9. Optiland 0.7.1.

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
DISTANCE = 1e-06  # of the object

POSITIONS = {  # d10
    1: (6.656764,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.57449e-06, 2.01006e-07, -1.47522e-09, 8.45052e-12),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 3.2, 1.5168),  # 1
        (INF, 433.44, None),
        (17.338, 2.37, 1.7725),
        (61.199, 3.53, None),
        (-32.82, 1.14, 1.80518),  # 5
        (20.606, 1.38, None),
        (47.18, 5.58, 1.834),
        (-23.995, 31.47, None),
        (-14.59, 1.0, 1.53046),
        (-26.33, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747818B2/example-9")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
