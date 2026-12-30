"""Camera lens, 11 elements, 12.187 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.6  # no value depends on it

POSITIONS = {  # object distance, d19, d21
    1: (INF, 3.0348, 15.043251),
    2: (139.23, 1.4977, 16.681551),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.5882, -3.2612e-05, 1.3916e-07, -1.3823e-09, 6.9311e-12, 0.0),
    4: (-0.2345, -0.00010137, -1.7688e-07, -1.1612e-08, 1.2299e-10, -8.6949e-13),
    18: (-38.907, 7.1773e-05, 1.7227e-06, -1.3823e-09, 6.9311e-12, 0.0),
    19: (-2.6656, 6.5273e-07, 1.7649e-06, 2.562e-09, 1.6732e-10, 6.6546e-13),
}  # fmt: skip


def rows(d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (33.689, 1.75, 1.7859),  # 1
        (14.086, 2.476, None),
        (17.166, 1.7, 1.6779),
        (9.445, 4.947, None),
        (92.675, 2.74, 1.883),  # 5
        (-40.381, 0.635, None),
        (-27.836, 1.2, 1.48749),
        (13.649, 3.437, 1.72151),
        (82.751, 1.645, None),
        (52.005, 0.9, 1.76182),  # 10
        (17.076, 0.189, None),
        (12.054, 3.382, 1.697),
        (-43.211, 1.134, None),
        (INF, 4.73, None),
        (-8.981, 0.8, 1.80518),  # 15
        (28.124, 2.284, 1.883),
        (-41.231, 0.15, None),
        (56.295, 4.921, 1.7432),
        (-14.456, d19, None),
        (25.519, 3.571, 1.51742),  # 20
        (-1000.0, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8248716B2/example-1")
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
