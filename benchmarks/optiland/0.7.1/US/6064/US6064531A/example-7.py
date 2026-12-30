"""Zoom lens, 6 elements, 36.27 to 69.826 mm, f/4.662 to 7.041. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d12
    1: (2.76333, 10.27424, 9.884546),
    2: (12.01498, 1.0, 35.376969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00010518, -1.2249e-06, 7.0692e-08, -9.2855e-10),
    11: (0.0, 8.5254e-05, 9.4307e-07, -1.2857e-08, 9.7299e-11),
}  # fmt: skip


def rows(d3, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (15.5144, 2.6, 1.6516),  # 1
        (40.5816, 1.6368, 1.84666),
        (25.5818, d3, None),
        (INF, 2.3321, None),
        (-8.0334, 1.3226, 1.84666),  # 5
        (-10.6708, 0.1, None),
        (-135.1863, 3.5, 1.52542),
        (-10.5016, d8, None),
        (-26.3278, 2.5, 1.6398),
        (-19.7764, 2.499, None),  # 10
        (-11.4612, 1.9, 1.52542),
        (530.5874, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6064531A/example-7")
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
print(json.dumps(out))
