"""Camera lens, 10 elements, 18.3 mm, f/2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.92  # no value depends on it

POSITIONS = {  # object distance, d10, d18
    1: (INF, 4.97, 14.95),
    2: (200.0, 4.86, 16.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2533, -2.254e-05, 4.226e-07, -1.066e-08, 6.961e-11),
    18: (-24.622, -8.962e-05, 1.92e-06, -1.294e-08, 4.865e-11),
}  # fmt: skip


def rows(d10, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (32.81, 1.0, 1.4875),  # 1
        (8.59, 3.2, None),
        (25.44, 1.5, 1.6259),
        (36.81, 0.1, None),
        (21.62, 1.5, 1.5174),  # 5
        (59.19, 1.4, None),
        (-20.2, 0.9, 1.6398),
        (16.33, 2.6, 1.883),
        (-30.6, 2.2, None),
        (INF, d10, None),  # 10
        (23.0, 4.0, 1.883),
        (-15.98, 0.8, 1.6129),
        (32.12, 2.6, None),
        (-20.8, 0.8, 1.8467),
        (31.58, 3.4, 1.8348),  # 15
        (-28.0, 0.1, None),
        (-75.33, 2.0, 1.854),
        (-26.27, d18, None),
        (INF, 2.5, 1.5168),
        (INF, 0.510334, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-15")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
