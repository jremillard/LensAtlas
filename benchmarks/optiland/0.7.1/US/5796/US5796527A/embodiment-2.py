"""Zoom lens, 5 elements, 38.6 to 73.1 mm, f/4.8 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (13.2383, 10.587403),
    2: (6.8214, 28.695078),
    3: (3.5762, 46.028381),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -8.2867e-05, -4.6629e-07, -5.8074e-09, 2.3495e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-39.35, 1.5, 1.7552),  # 1
        (-101.3413, 0.15, None),
        (26.4436, 3.0, 1.58518),
        (21.3298, 4.5, None),
        (37.7573, 4.5, 1.5168),  # 5
        (-14.7141, 0.5, None),
        (INF, d7, None),
        (-23.9406, 3.0, 1.58518),
        (-16.8925, 6.0, None),
        (-13.6127, 1.8, 1.79631),  # 10
        (-79.7495, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5796527A/embodiment-2")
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
