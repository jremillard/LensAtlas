"""Zoom lens, 10 elements, 28.9 to 78.03 mm, f/3.5 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (3.47, 10.43, 8.46),
    2: (6.85, 4.99, 26.81),
    3: (9.62, 2.15, 50.19),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 6.5631e-05, -4.88378e-08, 7.39501e-10),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-71.73, 1.5, 1.80518),  # 1
        (140.769, 0.15, None),
        (61.864, 4.2, 1.7725),
        (-47.498, d4, None),
        (-17.836, 1.3, 1.83481),  # 5
        (12.322, 4.3, 1.80518),
        (-176.071, 2.48, None),
        (18.502, 6.42, 1.48749),
        (-11.136, 1.9, 1.80518),
        (-28.879, 0.1, None),  # 10
        (65.143, 2.6, 1.58913),
        (-17.705, d12, None),
        (-280.995, 3.2, 1.80518),
        (-21.084, 0.1, None),
        (-40.78, 1.3, 1.83481),  # 15
        (98.461, 3.83, None),
        (-12.63, 1.4, 1.804),
        (-346.647, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315439A/example-3")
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
