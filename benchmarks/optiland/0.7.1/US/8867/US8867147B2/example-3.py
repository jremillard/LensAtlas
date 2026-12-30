"""Wide-angle lens, 14 elements, 18.4 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.92  # no value depends on it

POSITIONS = {  # object distance, d21, d26
    1: (INF, 3.25, 40.048825),
    2: (532.34, 2.61, 40.678825),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9329, 7.1246e-06, 1.5023e-08, -5.7385e-11, 0.0),
    4: (1.0611, 5.9249e-06, 1.1348e-08, 8.2102e-11, 0.0),
    24: (0.0, -6.7821e-06, -7.6951e-09, 3.1216e-11, -7.677e-14),
}  # fmt: skip


def rows(d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (46.689, 2.5, 1.6779),  # 1
        (15.662, 12.59, None),
        (49.621, 2.0, 1.741),
        (24.385, 10.01, None),
        (-52.182, 2.0, 1.49782),  # 5
        (48.151, 3.96, None),
        (42.796, 7.47, 1.8044),
        (-70.815, 0.8, None),
        (29.872, 3.0, 1.83481),
        (22.318, 4.17, None),  # 10
        (38.373, 1.0, 1.62374),
        (18.57, 10.45, 1.5168),
        (-44.148, 0.1, None),
        (INF, 5.0, None),
        (-51.745, 1.0, 1.83481),  # 15
        (81.989, 0.1, None),
        (38.285, 4.9, 1.57099),
        (-193.104, 0.11, None),
        (-249.218, 1.0, 1.77279),
        (41.277, 8.31, 1.49782),  # 20
        (-37.82, d21, None),
        (46.769, 7.54, 1.49782),
        (-42.145, 0.1, None),
        (-602.68, 1.0, 1.8061),
        (23.141, 7.63, 1.58913),  # 25
        (-97.706, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8867147B2/example-3")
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
