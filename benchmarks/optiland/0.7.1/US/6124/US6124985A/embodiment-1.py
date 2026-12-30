"""Zoom eyepiece, 7 elements, 60.57 to 25.69 mm, f/3 to 1.4. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d13
    1: (20.9, 2.37, 37.238175),
    2: (9.5, 13.76, 33.503312),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 6.63e-05, 0.0),
    7: (0.0, -6.32e-06, 0.0),
    8: (0.0, 5.45e-06, 3.68e-09),
}  # fmt: skip


def rows(d2, d6, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (28.7, 4.0, 1.51633),  # 1
        (-176.08, d2, None),
        (-17.279, 1.5, 1.744),
        (43.0, 1.6, None),
        (-48.425, 1.5, 1.49176),  # 5
        (143.44, d6, None),
        (133.832, 10.0, 1.49176),
        (-26.0, 0.2, None),
        (197.685, 3.5, 1.78472),
        (45.0, 12.9, 1.62041),  # 10
        (-45.0, 0.2, None),
        (44.03, 9.5, 1.51633),
        (-712.969, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124985A/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
