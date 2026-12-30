"""Zoom lens, 11 elements, 18.52 to 53 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19
    1: (26.71, 3.7, 15.77, 37.537077),
    2: (2.5, 17.27, 2.2, 61.703892),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.7053e-05, -5.7717e-08, 7.7623e-11, -6.2272e-13),
}  # fmt: skip


def rows(d6, d11, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (67.301, 1.3, 1.62299),  # 1
        (16.981, 8.08, None),
        (113.962, 1.2, 1.60793),
        (19.814, 1.98, None),
        (31.47, 3.26, 1.80524),  # 5
        (75.522, d6, None),
        (117.936, 2.51, 1.52682),
        (-38.752, 0.1, None),
        (20.698, 3.9, 1.48749),
        (-36.164, 1.0, 1.84666),  # 10
        (-153.476, d11, None),
        (-46.578, 2.06, 1.80518),
        (-16.588, 1.0, 1.73147),
        (43.771, d14, None),
        (132.973, 2.93, 1.603),  # 15
        (-27.789, 0.1, None),
        (-349.749, 4.16, 1.53664),
        (-14.513, 1.0, 1.80518),
        (-35.67, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7307794B2/embodiment-6-lens-table-7")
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
