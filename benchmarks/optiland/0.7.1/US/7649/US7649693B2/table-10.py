"""Zoom lens, 14 elements, 20 to 88 mm, f/2.89 to 4.66. Optiland 0.7.1.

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

POSITIONS = {  # d2, d9, d16, d18, d20, d25
    1: (3.447, 38.0, 4.372, 3.181, 7.887, 2.0),
    2: (24.779, 15.015, 4.221, 3.332, 10.468, 8.255),
    3: (43.0, 1.0, 2.0, 5.553, 18.215, 16.076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -7.08e-08, -1.98e-10, -3.45e-12, -1.17e-15),
    7: (-0.1092, -1.09e-05, -4.7e-08, 1.86e-10, -8.7e-13),
    10: (0.0, -1.41e-05, -2.15e-08, -1.68e-10, 7.12e-13),
    16: (0.2549, 2.68e-05, -1.25e-07, 7.04e-10, -5.36e-12),
    19: (0.0, 7.99e-05, 2.45e-07, -1.77e-10, 5.78e-11),
    20: (0.0, 4.9e-05, 3.26e-07, -8.57e-10, 7.3256e-11),
}  # fmt: skip


def rows(d2, d9, d16, d18, d20, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (59.37, 9.0, 1.618),  # 1
        (260.955, d2, None),
        (133.403, 2.0, 1.835),
        (17.57, 6.501, None),
        (472.303, 1.7, 1.835),  # 5
        (45.831, 0.2, 1.5361),
        (34.599, 3.013, None),
        (49.99, 4.185, 1.9229),
        (5000.0, d9, None),
        (19.172, 0.2, 1.5146),  # 10
        (19.221, 4.635, 1.4875),
        (-300.0, 5.0, None),
        (INF, 3.25, None),
        (20.595, 0.9, 1.9037),
        (11.395, 4.368, 1.623),  # 15
        (-60.206, d16, None),
        (-167.453, 1.0, 1.9037),
        (24.684, d18, None),
        (50.507, 2.4, 1.5831),
        (-51.079, d20, None),  # 20
        (-13.347, 1.8, 1.883),
        (-5000.0, 3.275, 1.8467),
        (-36.845, 1.0, None),
        (45.259, 3.088, 1.9229),
        (-500.0, d25, None),  # 25
        (INF, 2.01, 1.5523),
        (INF, 2.1, None),
        (INF, 0.5, 1.5567),
        (INF, 1.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7649693B2/table-10")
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
