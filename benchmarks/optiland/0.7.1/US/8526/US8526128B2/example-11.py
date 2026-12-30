"""Camera lens, 9 elements, 18.3 mm, f/2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d8, d16
    1: (INF, 4.46, 14.1),
    2: (200.0, 3.85, 15.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    3: (16.511, 1.057e-05, -8.295e-07, 3.194e-08, -4.098e-10, -1.55e-12, 7.232e-14, -6.999e-16, -5.662e-18),
    15: (0.0, -9.157e-05, 1.096e-06, -5.305e-08, 1.237e-09, -1.839e-11, 1.517e-13, -5.705e-16, 3.284e-19),
}  # fmt: skip


def rows(d8, d16):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (23.72, 1.1, 1.6516),  # 1
        (9.52, 3.4, None),
        (59.04, 1.7, 1.8061),
        (-90.61, 1.1, None),
        (-18.02, 0.9, 1.6129),  # 5
        (13.37, 3.0, 1.8348),
        (-29.58, 2.2, None),
        (INF, d8, None),
        (21.55, 4.3, 1.8348),
        (-13.34, 0.8, 1.575),  # 10
        (31.58, 2.9, None),
        (-16.16, 0.8, 1.8467),
        (31.25, 3.9, 1.8348),
        (-19.67, 0.1, None),
        (-181.46, 2.0, 1.854),  # 15
        (-41.88, d16, None),
        (INF, 2.5, 1.5168),
        (INF, 0.44735, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-11")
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
