"""Disc reading optics, 3 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 6
EPD = 0.18  # no value depends on it
DISTANCE = 0.55  # of the object

POSITIONS = {  # d2, d5, d8, d9
    1: (22.05, 3.0, 1.6, 0.6),
    2: (12.4, 12.83, 1.42, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.46211, -0.00081009, -0.00018077, -2.3378e-05, -8.71e-06),
    8: (-20.447, 0.0091069, -0.0035507, 0.00078952, -6.8843e-05),
}  # fmt: skip


def rows(d2, d5, d8, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (INF, 3.0, 1.51455),  # 1
        (INF, d2, None),
        (39.8985, 2.0, 1.80186),
        (13.6343, 3.0, 1.58701),
        (-17.4703, d5, None),  # 5
        (INF, 0.0, None),
        (2.05, 2.6, 1.49005),
        (-5.187, d8, None),
        (INF, d9, 1.58),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754513A/example-8")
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
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
