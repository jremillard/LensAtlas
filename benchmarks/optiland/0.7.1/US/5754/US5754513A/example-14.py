"""Disc reading optics, 1 lens, NA 0.6, for substrates of 0.6 and 1.2 mm. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d3
    1: (34.713, 1.587, 0.6),
    2: (22.383, 1.406, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.60863, -0.00042709, -0.00014972, -1.0456e-06, -4.6795e-07),
    2: (-13.649, 0.0037282, -0.0002851, 1.4993e-05, 1.8998e-09),
}  # fmt: skip


def rows(d2, d3):
    """Surfaces 1 to 3: radius, thickness, index."""
    return [
        (2.08, 3.1, 1.49446),  # 1
        (-3.539, d2, None),
        (INF, d3, 1.58),  # 3
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754513A/example-14")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
