"""Zoom lens, 9 elements, 36 to 68 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d17
    1: (41.0, 1.0, 37.849185),
    2: (17.67, 8.34, 37.905204),
    3: (1.8, 17.77, 37.996138),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 1.0317e-06, -2.2632e-09, 1.2723e-12),
}  # fmt: skip


def rows(d7, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (69.093, 1.8, 1.79952),  # 1
        (25.618, 8.85, None),
        (2872.647, 1.7, 1.7725),
        (128.742, 0.1, None),
        (34.091, 4.52, 1.80518),  # 5
        (58.975, 0.2, 1.58921),
        (58.975, d7, None),
        (36.49, 3.73, 1.7725),
        (-293.149, 2.7, None),
        (25.382, 3.66, 1.7725),  # 10
        (189.788, 0.69, None),
        (-160.084, 6.87, 1.80518),
        (17.72, 6.02, None),
        (987.761, 2.58, 1.62588),
        (-36.915, d15, None),  # 15
        (-180.493, 1.5, 1.58913),
        (-434.076, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4844599A/example-1")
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
