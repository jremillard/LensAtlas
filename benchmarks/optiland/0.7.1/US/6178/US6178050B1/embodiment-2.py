"""Zoom lens, 11 elements, 46.011 to 77.2 mm, f/4 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d15, d21
    1: (INF, 2.92, 14.35, 20.5),
    2: (INF, 2.92, 10.06, 31.71),
    3: (INF, 2.92, 3.2, 61.32),
    4: (2359.4, 2.5, 14.78, 20.5),
    5: (2352.4, 2.5, 10.48, 31.71),
    6: (2329.6, 2.49, 3.63, 61.32),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -3.337e-07, -1.356e-08, 1.375e-10),
    15: (0.0, 1.594e-05, 6.002e-08, -1.551e-10),
    16: (0.0, -1.341e-06, 3.328e-09, -1.816e-12),
}  # fmt: skip


def rows(d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (82.971, 2.0, 1.6968),  # 1
        (19.002, 5.83, None),
        (320.023, 2.6, 1.48749),
        (-252.47, 0.66, None),
        (50.527, 3.2, 1.6393),  # 5
        (99.516, 5.47, None),
        (19.328, 3.2, 1.70154),
        (24.845, 5.84, None),
        (INF, d9, None),
        (27.902, 3.68, 1.51634),  # 10
        (-31.156, 1.4, 1.80518),
        (401.538, 1.86, None),
        (-372.362, 1.2, 1.74147),
        (40.527, 3.03, 1.744),
        (-32.022, d15, None),  # 15
        (-104.574, 3.7, 1.59551),
        (-24.131, 0.66, None),
        (-41.296, 1.6, 1.788),
        (-99.091, 4.91, None),
        (-18.681, 2.0, 1.788),  # 20
        (-93.353, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6178050B1/embodiment-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
