"""Zoom lens, 5 elements, 39.06 to 69.08 mm, f/6 to 10.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (13.434, 6.217158),
    2: (6.705, 20.331959),
    3: (1.358, 40.166347),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -9.9806e-05, -5.63e-07, 1.0296e-08, -8.7238e-11),
    8: (0.0, 4.3924e-05, 1.3047e-07, 2.7814e-09, -9.8672e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (13.287, 1.8786, 1.53256),  # 1
        (21.6526, 2.0169, None),
        (-192.5812, 1.1521, 1.58423),
        (19.6616, 4.4237, None),
        (36.6235, 2.9779, 1.49241),  # 5
        (-14.6878, 1.0, None),
        (INF, d7, None),
        (-52.7977, 3.6586, 1.49241),
        (-55.0, 7.6922, None),
        (-11.0746, 1.9348, 1.49241),  # 10
        (-31.0748, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786945A/example-2")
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
