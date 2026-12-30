"""Disc reading optics, 2 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 1  # not given in the patent
EPD = 0.16  # no value depends on it
DISTANCE = 8.092  # of the object

POSITIONS = {  # d2, d4, d5
    1: (15.0, 1.585, 0.6),
    2: (2.74, 1.399, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.60863, -0.00042709, -0.00014972, -1.0456e-06, -4.6795e-07),
    4: (-13.649, 0.0037282, -0.0002851, 1.4993e-05, 1.8998e-09),
}  # fmt: skip


def rows(d2, d4, d5):
    """Surfaces 1 to 5: radius, thickness, index."""
    return [
        (-11.232, 2.0, 1.51455),  # 1
        (-5.828, d2, None),
        (2.08, 3.1, 1.49446),
        (-3.539, d4, None),
        (INF, d5, 1.58),  # 5
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754513A/example-23")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
