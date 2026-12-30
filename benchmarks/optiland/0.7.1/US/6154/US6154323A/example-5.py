"""Compact zoom with a diffractive surface, 39.33 to 67.55 mm, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (9.66639, 10.86),
    2: (5.71589, 22.64),
    3: (2.7, 38.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-18.859, -5.26777e-06, 2.22726e-07, 8.86103e-10, -3.3455e-11),
    2: (50.847, 5.74343e-05, 2.27456e-07, 1.25808e-08, -9.76059e-11),
    5: (7.81893e-05, 1.07097e-08, -3.17521e-10, 2.2942e-11, -5.12313e-13),
    7: (-106.045, -7.41004e-05, 3.70162e-06, -1.86312e-08, 1.36638e-10),
    8: (15.7542, 4.27535e-05, 5.62595e-08, 3.02944e-09, 1.27472e-10),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (56.50291, 2.0, 1.49241),  # 1
        (61.74751, 3.5449, None),
        (1526.90884, 10.05703, 1.51633),
        (-14.47316, 0.0, 1001.0),
        (-14.47267, 1.0, None),  # 5
        (INF, d6, None),
        (-39.63888, 2.0, 1.49241),
        (-39.66031, 6.1061, None),
        (-8.66745, 0.0, 1001.0),
        (-8.66761, 1.5, 1.51633),  # 10
        (-24.55864, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6154323A/example-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
