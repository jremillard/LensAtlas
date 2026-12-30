"""Wide-angle lens, 14 elements, 20.43 mm, f/2.84. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d20, d22, d25
    1: (INF, 3.3105, 1.5974, 38.1052),
    2: (183.325, 1.106, 1.4814, 40.4905),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 2.149e-05, -4.244e-09, 5.386e-10, -2.685e-12),
}  # fmt: skip


def rows(d20, d22, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (40.829, 5.35, 1.48749),  # 1
        (134.005, 0.1, None),
        (25.199, 1.5, 1.79504),
        (10.862, 5.35, None),
        (38.806, 1.3, 1.67025),  # 5
        (12.467, 3.2, None),
        (262.298, 2.15, 1.80458),
        (-100.528, 0.55, None),
        (-375.086, 1.4, 1.7481),
        (13.868, 5.35, 1.6727),  # 10
        (-51.061, 0.1, None),
        (41.413, 3.5, 1.6727),
        (602.176, 1.1, None),
        (-27.056, 3.4, 1.59507),
        (-15.804, 2.7, None),  # 15
        (-38.208, 3.75, 1.78797),
        (-16.474, 1.2, 1.7847),
        (103.533, 1.05, None),
        (152.349, 3.2, 1.50137),
        (-20.336, d20, None),  # 20
        (-80.0, 1.8, 1.49108),
        (-80.001, d22, None),
        (-83.42, 6.0, 1.6968),
        (-14.454, 1.6, 1.71736),
        (-27.124, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4957355A/embodiment-3")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
