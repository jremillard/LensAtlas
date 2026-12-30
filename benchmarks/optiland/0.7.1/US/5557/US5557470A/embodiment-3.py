"""Zoom lens, 14 elements, 36 to 103.125 mm, f/3.61 to 5.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d24
    1: (2.3535, 15.2403, 5.8628, 44.253273),
    2: (13.2695, 8.3932, 3.8932, 56.779947),
    3: (22.6872, 3.3461, 1.3337, 67.586702),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 9.076e-07, -3.311e-08, 1.608e-10, -3.345e-13),
}  # fmt: skip


def rows(d5, d12, d15, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (131.116, 2.125, 1.86074),  # 1
        (54.34, 8.75, 1.51823),
        (-120.729, 0.125, None),
        (47.605, 4.625, 1.77279),
        (97.625, d5, None),  # 5
        (54.092, 1.5, 1.7481),
        (15.608, 5.5, None),
        (-21.638, 1.25, 1.7481),
        (33.928, 2.625, 1.86074),
        (-1704.216, 0.125, None),  # 10
        (37.849, 1.875, 1.80458),
        (65.208, d12, None),
        (63.467, 5.5, 1.64),
        (-14.767, 1.25, 1.80411),
        (-48.912, d15, None),  # 15
        (18.342, 6.125, 1.50137),
        (-36.61, 3.0, 1.79631),
        (48.315, 5.125, None),
        (102.009, 4.875, 1.65844),
        (-30.372, 0.125, None),  # 20
        (98.869, 3.375, 1.62041),
        (-48.085, 3.25, None),
        (-16.963, 1.25, 1.80384),
        (-75.942, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5557470A/embodiment-3")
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
