"""Zoom lens, 11 elements, 38.81 to 183.37 mm, f/3.88 to 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d15, d21
    1: (1.507, 2.929, 4.6059, 19.9499, 7.927123),
    2: (13.7188, 4.2541, 3.2808, 11.5156, 28.752808),
    3: (22.8284, 5.3555, 2.1794, 6.7485, 52.137893),
    4: (28.1015, 6.2791, 1.2558, 3.893, 76.462165),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 1.41918e-05, -3.06586e-08, 5.44479e-10),
}  # fmt: skip


def rows(d3, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (76.4846, 4.27, 1.48749),  # 1
        (-37.9065, 1.381, 1.84666),
        (-62.8064, d3, None),
        (-38.7725, 1.0, 1.835),
        (25.8577, 1.0, None),  # 5
        (21.8269, 3.767, 1.76182),
        (-50.9382, d7, None),
        (-21.0028, 1.0, 1.8042),
        (305.688, d9, None),
        (INF, 1.758, None),  # 10
        (59.6582, 2.512, 1.5145),
        (-24.2827, 1.381, None),
        (44.8563, 3.767, 1.48749),
        (-14.7566, 1.0, 1.84666),
        (-23.6485, d15, None),  # 15
        (-409.2955, 3.391, 1.7552),
        (-30.3185, 0.984, None),
        (-84.3775, 1.256, 1.835),
        (88.838, 5.729, None),
        (-15.2948, 1.507, 1.8042),  # 20
        (-84.9742, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5946145A/embodiment-1")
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
