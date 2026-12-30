"""Document scanner lens, 38.90 mm, f/4.50, example 4. Optiland 0.7.1.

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

POSITIONS = {  # d8
    1: (1.054218,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.31404e-05, -1.84115e-07, -6.12936e-10, 1.35889e-12),
    4: (0.0, -4.3214e-05, -2.17569e-07, 3.5037e-10, 8.11068e-12),
    7: (0.0, 6.36218e-05, -2.74719e-07, 1.09686e-09, -1.03521e-12),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (INF, 3.2, 1.5168),  # 1
        (INF, 428.19, None),
        (38.353, 6.22, 1.84666),
        (24.257, 4.5, None),
        (69.817, 3.28, 1.48749),  # 5
        (-17.301, 42.65, None),
        (-18.025, 2.0, 1.53046),
        (INF, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747818B2/example-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
