"""Zoom lens, 13 elements, 35.999 to 102.994 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.1646, 14.8379, 10.3479, 40.586477),
    2: (11.9945, 8.6437, 9.6336, 49.828795),
    3: (22.1327, 2.3302, 9.48, 58.478297),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -6.974e-06, -4.332e-08, 2.56e-10, -1.31e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (120.145, 1.5, 1.80458),  # 1
        (52.949, 7.9, 1.5186),
        (-110.566, 0.1, None),
        (31.984, 3.8, 1.6968),
        (48.957, d5, None),  # 5
        (49.087, 1.8, 1.80411),
        (13.558, 5.4, None),
        (-26.793, 1.2, 1.80411),
        (114.932, 0.2, None),
        (30.047, 3.3, 1.86074),  # 10
        (-114.188, 1.2, 1.77279),
        (110.881, d12, None),
        (52.088, 3.2, 1.51835),
        (-42.661, 0.1, None),
        (19.984, 6.2, 1.5168),  # 15
        (-25.974, 3.0, 1.80384),
        (49.762, d17, None),
        (100.778, 3.5, 1.72342),
        (-31.102, 0.1, None),
        (146.905, 3.0, 1.80384),  # 20
        (-60.597, 2.5, None),
        (-20.403, 1.2, 1.80458),
        (-3247.71, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000551A/embodiment-3")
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
