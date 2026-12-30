"""Zoom lens, 12 elements, 28.8 to 103 mm, f/3.5 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d23
    1: (2.014, 14.581, 6.093, 43.415),
    2: (13.477, 8.142, 4.215, 55.574),
    3: (27.014, 1.416, 3.065, 71.302),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.355e-06, -1.877e-08, -5.232e-12, -7.221e-14),
    22: (0.0, -2.159e-05, -3.769e-08, -1.285e-10, 4.333e-13),
}  # fmt: skip


def rows(d5, d12, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (150.0, 1.6, 1.86074),  # 1
        (65.193, 7.5, 1.5168),
        (-201.063, 0.1, None),
        (38.552, 4.7, 1.67025),
        (92.468, d5, None),  # 5
        (50.334, 1.5, 1.74443),
        (11.892, 6.0, None),
        (-30.162, 1.2, 1.77279),
        (21.082, 2.5, 1.86074),
        (89.406, 0.4, None),  # 10
        (26.791, 2.3, 1.86074),
        (47.408, d12, None),
        (INF, 1.5, None),
        (31.605, 4.0, 1.50137),
        (-56.214, 0.1, None),  # 15
        (22.191, 5.0, 1.56384),
        (-24.447, 2.0, 1.80384),
        (39.928, 4.5, None),
        (INF, d19, None),
        (38.981, 6.0, 1.62041),  # 20
        (-25.65, 2.3, None),
        (-27.587, 1.8, 1.86994),
        (-93.762, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5699198A/table-16")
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
