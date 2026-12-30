"""Disc reading optics, 2 lenses, NA 0.602, for substrates of 0.6 and 1.2 mm. Optiland 0.7.1.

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
DISTANCE = 11.388  # of the object

POSITIONS = {  # d2, d4, d5
    1: (26.5, 1.382, 0.6),
    2: (5.85, 1.197, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.60493, 0.00012464, -0.00014937, 1.3621e-06, -2.9579e-07),
    4: (-15.736, 0.0055294, -0.00054766, 2.5845e-05, 1.1238e-06),
}  # fmt: skip


def rows(d2, d4, d5):
    """Surfaces 1 to 5: radius, thickness, index."""
    return [
        (-19.481, 2.0, 1.51455),  # 1
        (-11.222, d2, None),
        (1.911, 2.8, 1.49446),
        (-3.469, d4, None),
        (INF, d5, 1.58),  # 5
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754513A/example-20")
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
