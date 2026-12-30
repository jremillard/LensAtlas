"""Camera lens, 8 elements, 18.3 mm, f/2.51. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d15
    1: (INF, 2.72, 11.6),
    2: (200.0, 2.34, 13.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, 1.702e-05, 8.936e-07, 0.0, 0.0, 0.0),
    13: (-2.424, 0.0001035, 1.196e-06, 1.421e-09, -1.023e-10, 3.055e-13),
}  # fmt: skip


def rows(d8, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (32.7, 1.0, 1.603),  # 1
        (10.37, 4.7, None),
        (32.38, 2.0, 1.883),
        (433.33, 1.3, None),
        (-30.73, 0.8, 1.5927),  # 5
        (11.06, 4.0, 1.883),
        (-50.78, 2.1, None),
        (INF, d8, None),
        (21.19, 4.0, 1.883),
        (-13.84, 0.8, 1.7174),  # 10
        (18.12, 4.0, None),
        (-9.92, 0.8, 1.9068),
        (-17.66, 0.1, None),
        (-1601.33, 5.5, 1.883),
        (-15.0, d15, None),  # 15
        (INF, 2.5, 1.5168),
        (INF, 0.439797, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-12")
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
