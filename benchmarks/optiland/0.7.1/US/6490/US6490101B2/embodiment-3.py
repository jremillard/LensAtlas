"""Lens with several focus positions, 10 elements, 36 to 36.91 mm, f/3.6 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d19
    1: (INF, 13.534, 57.79828),
    2: (1435.908, 12.588, 58.74405),
    3: (178.1176, 5.792, 65.54002),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, 1.186e-05, 4.108e-09, 9.616e-12),
    19: (0.0, 1.32e-05, 1.544e-08, 9.317e-11),
}  # fmt: skip


def rows(d11, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (49.118, 2.0, 1.7725),  # 1
        (24.26, 7.882, None),
        (40.987, 2.0, 1.72916),
        (18.147, 12.696, None),
        (40.861, 5.059, 1.72151),  # 5
        (145.859, 2.047, None),
        (-668.374, 8.442, 1.54072),
        (-25.603, 7.888, 1.83481),
        (-378.567, 0.605, None),
        (-161.531, 6.75, 1.51742),  # 10
        (-29.941, d11, None),
        (27.219, 5.466, 1.48749),
        (-80.64, 1.3, 1.84666),
        (-260.582, 4.365, None),
        (INF, 9.486, None),  # 15
        (76.988, 1.3, 1.84666),
        (40.749, 0.881, None),
        (193.449, 2.203, 1.58636),
        (-148.734, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6490101B2/embodiment-3")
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
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
