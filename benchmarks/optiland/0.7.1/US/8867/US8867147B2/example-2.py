"""Wide-angle lens, 12 elements, 20.4 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11
    1: (INF, 11.67, 7.01),
    2: (583.06, 15.81, 2.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.499, -7.68272e-06, -1.86678e-08, -7.57497e-12, -1.46293e-13),
    4: (-1.5449, 2.20823e-05, 1.24878e-08, 1.05153e-10, -3.04569e-14),
    20: (-1.0, -1.10223e-05, -8.84178e-10, -7.31469e-12, 0.0),
}  # fmt: skip


def rows(d8, d11):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (58.184, 2.5, 1.6779),  # 1
        (15.5, 7.92, None),
        (36.85, 2.0, 1.741),
        (24.431, 9.97, None),
        (-45.723, 2.0, 1.49782),  # 5
        (64.259, 1.29, None),
        (58.335, 6.52, 1.8044),
        (-77.755, d8, None),
        (44.405, 1.0, 1.83481),
        (21.0, 8.44, 1.62374),  # 10
        (112.446, d11, None),
        (INF, 1.1, None),
        (51.855, 7.86, 1.49782),
        (-55.109, 1.0, 1.77279),
        (337.63, 0.1, None),  # 15
        (40.646, 9.15, 1.49782),
        (-50.439, 4.1, None),
        (125.172, 5.52, 1.49782),
        (-52.959, 0.1, None),
        (-115.391, 1.0, 1.8061),  # 20
        (21.015, 9.19, 1.58913),
        (-72.261, 39.00484, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8867147B2/example-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
