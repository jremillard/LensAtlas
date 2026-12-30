"""Zoom lens, 18 elements, 18.5 to 105 mm, f/3.52 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d14, d25, d32
    1: (2.098, 27.305, 6.951, 38.01658),
    2: (28.005, 6.199, 2.079, 69.944286),
    3: (39.057, 1.8, 1.45, 81.06206),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.6583e-05, -3.4315e-08, 5.6539e-11, 1.1203e-13),
    21: (7.3238, 3.2157e-05, 7.3537e-08, 5.5691e-10, 0.0),
    26: (18.1791, -3.0045e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (134.7329, 2.0, 1.84666),  # 1
        (68.5573, 6.5591, 1.48749),
        (-633.6719, 0.1, None),
        (53.4321, 5.1596, 1.658441),
        (189.7811, d5, None),  # 5
        (182.9094, 0.15, 1.55389),
        (103.7413, 1.2, 1.804),
        (14.5151, 6.9532, None),
        (-31.1324, 1.0, 1.804398),
        (49.3719, 0.1, None),  # 10
        (35.0, 4.2243, 1.84666),
        (-32.7363, 1.0764, None),
        (-20.5005, 1.0, 1.788),
        (-44.0388, d14, None),
        (INF, 0.5, None),  # 15
        (40.834, 2.7262, 1.516798),
        (-38.4648, 0.1, None),
        (27.3585, 3.2934, 1.497),
        (-32.0272, 1.0, 1.85026),
        (-179.9291, 3.0, None),  # 20
        (-35.4208, 0.1, 1.55389),
        (-35.7415, 1.0, 1.5168),
        (32.9221, 1.5617, 1.84666),
        (45.6074, 1.5, None),
        (INF, d25, None),  # 25
        (162.6073, 3.2, 1.51612),
        (-34.1598, 0.5, None),
        (90.0, 2.9026, 1.563839),
        (-53.8564, 1.3, 1.85026),
        (61.1613, 1.3249, None),  # 30
        (-309.5498, 3.6147, 1.48749),
        (-25.183, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8238039B2/example-3")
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
