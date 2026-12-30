"""Zoom lens, 10 elements, 29 to 57.997 mm, f/2.9 to 5.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (3.8905, 8.8773, 5.997),
    2: (9.246, 1.0, 33.736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-97.78951817, 0.0001133423111, 2.454643376e-07, 6.44797026e-09, -4.312734797e-11),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-18.393, 1.56, 1.84666),  # 1
        (-29.446, 0.1, None),
        (-145.958, 2.2, 1.56907),
        (-20.154, d4, None),
        (-17.432, 0.8, 1.62041),  # 5
        (8.268, 3.25, 1.81474),
        (200.0, 0.19, None),
        (1999.8, 3.85, 1.497),
        (-20.176, 0.12, None),
        (-135.644, 6.0, 1.5924),  # 10
        (-8.175, 1.2, 1.84666),
        (-13.54, d12, None),
        (-54.766, 1.99, 1.84666),
        (-26.246, 0.12, None),
        (-75.802, 1.2, 1.62299),  # 15
        (35.567, 6.48, None),
        (-14.223, 1.2, 1.7725),
        (-40.331, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956185A/example-2")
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
