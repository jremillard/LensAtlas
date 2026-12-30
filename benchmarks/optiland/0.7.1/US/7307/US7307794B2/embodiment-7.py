"""Zoom lens, 12 elements, 18.41 to 52 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20
    1: (27.82, 3.87, 14.12, 37.196338),
    2: (2.5, 15.79, 2.2, 62.519788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.6706e-05, -5.5801e-08, 7.5773e-11, -4.9406e-13),
}  # fmt: skip


def rows(d7, d12, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (73.144, 1.3, 1.62299),  # 1
        (19.719, 7.29, None),
        (92.496, 1.2, 1.65265),
        (24.326, 0.1, 1.52972),
        (19.155, 2.85, None),  # 5
        (32.276, 3.33, 1.84678),
        (68.504, d7, None),
        (302.026, 2.27, 1.55552),
        (-40.662, 0.1, None),
        (19.624, 4.72, 1.48749),  # 10
        (-33.153, 1.1, 1.84666),
        (-227.921, d12, None),
        (-41.573, 2.09, 1.84666),
        (-15.478, 1.0, 1.74711),
        (46.805, d15, None),  # 15
        (96.825, 2.95, 1.6831),
        (-29.253, 0.1, None),
        (-804.997, 4.09, 1.51601),
        (-14.963, 1.0, 1.80518),
        (-37.81, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7307794B2/embodiment-7")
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
