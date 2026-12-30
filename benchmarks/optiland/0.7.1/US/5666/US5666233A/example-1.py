"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10
    1: (14.962, 7.4),
    2: (6.788, 30.8),
    3: (1.881, 69.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00015355, 2.8713e-07, -1.1664e-08, 1.7026e-10),
    2: (0.0, -8.7802e-05, 1.0008e-06, -1.4221e-08, 2.4843e-10),
    7: (0.0, 4.9248e-05, 3.5246e-07, 3.3345e-09, 0.0),
    8: (0.0, 1.7051e-06, 5.0487e-08, -9.0931e-10, 0.0),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (46.795, 2.0, 1.49241),  # 1
        (42.131, 2.2, None),
        (128.261, 2.5, 1.72342),
        (17.008, 8.9, 1.58913),
        (-15.623, 1.0, None),  # 5
        (INF, d6, None),
        (-40.211, 3.0, 1.58423),
        (-24.142, 4.7, None),
        (-11.178, 1.8, 1.741),
        (-44.202, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666233A/example-1")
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
