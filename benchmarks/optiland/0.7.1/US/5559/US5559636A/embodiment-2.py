"""Zoom lens, 10 elements, 36.04 to 68 mm, f/2.8 to 3.9. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d19
    1: (3.49, 9.51, 8.486953),
    2: (5.34, 5.01, 19.709522),
    3: (7.25, 1.72, 33.650176),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 1.914e-05, 1.2126e-08, 7.1842e-11),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-36.824, 1.5, 1.84666),  # 1
        (-97.34, 0.1, None),
        (47.242, 4.39, 1.7725),
        (-51.27, d4, None),
        (-23.13, 1.2, 1.83481),  # 5
        (32.779, 4.37, 1.80518),
        (-114.808, 4.01, None),
        (28.725, 6.7, 1.48749),
        (-14.66, 1.5, 1.80518),
        (-22.266, 0.11, None),  # 10
        (86.688, 3.0, 1.58913),
        (-56.827, 1.0, None),
        (INF, d13, None),
        (-49.559, 3.42, 1.80518),
        (-24.843, 1.84, None),  # 15
        (-35.835, 1.3, 1.834),
        (-217.047, 3.24, None),
        (-17.882, 1.4, 1.7725),
        (-481.791, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5559636A/embodiment-2")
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
