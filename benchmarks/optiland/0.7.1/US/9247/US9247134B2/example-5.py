"""Camera lens, 9 elements, 23 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11
    1: (INF, 2.623, 5.073),
    2: (925.301, 3.506, 4.19),
    3: (234.0, 6.196, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -2.44408e-05, -3.33996e-08, 0.0),
    13: (0.0, 4.37817e-05, -1.40417e-07, 3.65864e-10),
}  # fmt: skip


def rows(d8, d11):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (19.239, 1.5, 1.48749),  # 1
        (10.408, 9.874, None),
        (-12.658, 5.279, 1.83481),
        (-15.861, 0.2, None),
        (32.372, 0.8, 1.84666),  # 5
        (17.568, 4.615, 1.83481),
        (-61.4, 0.8, None),
        (INF, d8, None),
        (-291.851, 0.8, 1.7433),
        (14.173, 3.043, 1.497),  # 10
        (95.544, d11, None),
        (23.372, 4.586, 1.58313),
        (-20.098, 0.2, None),
        (79.06, 0.8, 1.69895),
        (12.877, 2.229, 1.91082),  # 15
        (17.245, 19.578, None),
        (INF, 3.0, 1.5168),
        (INF, 0.99722, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9247134B2/example-5")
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
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
