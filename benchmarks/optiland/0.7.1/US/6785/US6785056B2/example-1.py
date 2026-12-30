"""Zoom lens, 8 elements, 4.49823 to 12.9002 mm, f/2.5234 to 4.5401. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d12, d14, d20
    1: (13.32311, 1.72237, 1.2, 1.209108),
    2: (4.84747, 9.30698, 0.6, 1.217837),
    3: (1.5, 15.42999, 1.2, 1.208061),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00034145, -1.1843e-05, 5.7153e-07),
    8: (0.0, -0.00065802, 1.2613e-05, -1.8636e-06),
    15: (0.0, -0.00053407, 2.0151e-05, -1.273e-06),
}  # fmt: skip


def rows(d6, d12, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (18.097, 0.7, 1.7725),  # 1
        (5.802, 2.1, None),
        (-177.9703, 1.1, 1.6935),
        (51.8035, 0.2, None),
        (10.6733, 1.6, 1.84666),  # 5
        (18.0845, d6, None),
        (INF, 1.2, None),
        (7.2593, 1.7, 1.8061),
        (-18.3091, 0.2, None),
        (15.609, 1.5, 1.7725),  # 10
        (-43.4179, 0.6, 1.84666),
        (5.1331, d12, None),
        (-41.6479, 1.5, 1.48749),
        (-10.1261, d14, None),
        (7.2826, 1.5, 1.48749),  # 15
        (50.0, 0.5, None),
        (INF, 1.6, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785056B2/example-1")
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
