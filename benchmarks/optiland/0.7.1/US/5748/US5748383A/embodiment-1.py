"""Zoom lens, 12 elements, 30.9 to 147.833 mm, f/4.28 to 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d16, d22
    1: (1.3329, 7.2489, 3.4992, 18.1965, 7.5727),
    2: (11.7434, 3.9698, 4.1256, 10.4219, 27.071515),
    3: (22.1481, 2.0599, 4.9212, 4.7835, 51.695957),
    4: (27.2882, 1.8177, 5.2106, 1.8177, 69.732886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.6042, 4.7314e-06, -3.61077e-07, -5.45939e-09, 2.94834e-10),
    16: (-0.2817, 5.14723e-05, 1.96845e-07, -1.73463e-08, 3.96586e-10),
}  # fmt: skip


def rows(d3, d8, d11, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (41.5078, 5.4529, 1.48749),  # 1
        (-55.2266, 1.3329, 1.84666),
        (-113.7644, d3, None),
        (-74.5157, 0.9694, 1.8042),
        (14.7591, 3.4674, None),  # 5
        (19.1638, 4.2412, 1.71736),
        (-21.9421, 0.9694, 1.835),
        (96.1461, d8, None),
        (139.1311, 1.8176, 1.6228),
        (-25.7561, 1.2118, None),  # 10
        (INF, d11, None),
        (-13.4641, 2.4235, 1.48749),
        (-11.1444, 0.9694, 1.84666),
        (-25.4463, 0.1212, None),
        (50.7008, 3.0294, 1.5168),  # 15
        (-12.5596, d16, None),
        (-79.9123, 3.1162, 1.80518),
        (-23.2642, 0.1212, None),
        (-53.8623, 1.2118, 1.7725),
        (186.7832, 5.2044, None),  # 20
        (-14.3495, 1.4541, 1.835),
        (-63.8978, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5748383A/embodiment-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
