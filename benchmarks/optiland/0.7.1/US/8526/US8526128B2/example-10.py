"""Camera lens, 8 elements, 19 mm, f/2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.95  # no value depends on it

POSITIONS = {  # object distance, d7, d15
    1: (INF, 4.18, 16.3),
    2: (200.0, 3.66, 18.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.414, 7.104e-05, 8.861e-07, 2.716e-09, -7.117e-11, 2.029e-12),
    15: (0.0, 7.987e-05, -3.354e-07, 1.75e-08, -2.011e-10, 9.573e-13),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (20.04, 0.8, 1.6188),  # 1
        (9.52, 6.8, None),
        (-21.04, 1.0, 1.6727),
        (-64.44, 0.1, None),
        (30.67, 2.5, 1.816),  # 5
        (-40.21, 2.1, None),
        (INF, d7, None),
        (22.42, 4.1, 1.883),
        (-13.96, 1.0, 1.6259),
        (26.17, 3.3, None),  # 10
        (-13.72, 0.9, 1.8081),
        (93.61, 2.6, 1.8348),
        (-19.29, 0.1, None),
        (-83.67, 2.0, 1.8061),
        (-26.05, d15, None),  # 15
        (INF, 2.5, 1.5168),
        (INF, 0.457075, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-10")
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
