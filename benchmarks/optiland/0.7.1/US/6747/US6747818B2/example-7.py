"""Document scanner lens of 4 elements, 73.20 mm, f/6.01, example 7. Optiland 0.7.1.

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
    1: (4.697213,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.76635e-06, 6.30996e-09, -1.85384e-12, -5.96053e-16),
    10: (0.0, -4.68601e-06, 1.26013e-09, 3.19086e-12, -1.87719e-15),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 3.2, 1.5168),  # 1
        (INF, 441.84, None),
        (37.478, 3.44, 1.6968),
        (197.21, 7.91, None),
        (-62.309, 8.0, 1.71736),  # 5
        (38.767, 2.54, None),
        (67.415, 8.0, 1.70154),
        (-46.115, 83.36, None),
        (-62.269, 2.0, 1.53046),
        (277.552, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747818B2/example-7")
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
