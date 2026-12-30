"""Zoom lens, 11 elements, 39.1404 to 185.6034 mm, f/3.88 to 11.03. Optiland 0.7.1.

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
    1: (1.52, 3.1692, 4.4308, 20.7598, 7.9804),
    2: (13.6819, 4.2974, 3.3026, 11.9921, 29.6382),
    3: (22.0757, 5.3942, 2.2058, 7.2574, 54.4074),
    4: (28.6921, 6.3333, 1.2667, 4.18, 78.3845),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 2.48433e-05, 4.04532e-08, -2.85972e-10),
}  # fmt: skip


def rows(d3, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (73.1567, 4.307, 1.48749),  # 1
        (-39.1087, 1.393, 1.84666),
        (-64.5503, d3, None),
        (-46.5542, 1.013, 1.8042),
        (21.4634, 0.887, None),  # 5
        (19.8299, 3.42, 1.76182),
        (-73.267, d7, None),
        (-22.7369, 1.013, 1.7725),
        (436.3215, d9, None),
        (INF, 1.773, None),  # 10
        (39.1568, 3.8, 1.48749),
        (-14.4724, 1.013, 1.84666),
        (-25.6533, 0.633, None),
        (60.5646, 2.533, 1.5145),
        (-24.9534, d15, None),  # 15
        (-295.5822, 3.42, 1.72825),
        (-27.708, 0.76, None),
        (-57.5935, 1.267, 1.8042),
        (126.6667, 5.827, None),
        (-15.445, 1.52, 1.8042),  # 20
        (-89.3643, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5946145A/embodiment-4")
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
