"""US7426085B2/embodiment-8: zoom lens, 12 elements, 5.6 to 55.87 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d13, d19, d21, d26; F/4 is assumed, no result depends on it
    1: (5.6, 4.0, 0.6, 22.958, 6.87, 9.243, 1.091207),
    2: (17.78, 4.0, 10.177, 9.039, 11.57, 18.463, 1.077287),
    3: (55.87, 4.0, 19.495, 2.1, 21.064, 15.907, 1.114021),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.94613e-04, 3.42754e-06, -1.36154e-07, 7.20999e-09),
    15: (0.0, -7.97329e-05, 6.33797e-08, -1.42916e-08, 1.27635e-10),
    20: (0.0, -5.27869e-05, 8.63176e-08, 1.15686e-09, -2.44882e-10),
}  # fmt: skip


def rows(d5, d13, d19, d21, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (35.649, 1.0, (1.84666, 23.78)),  # 1
        (24.155, 4.6, (1.497, 81.61)),
        (INF, 0.15, None),
        (27.312, 2.9, (1.7725, 49.65)),
        (84.456, d5, None),  # 5
        (84.456, 0.65, (1.834, 37.35)),
        (5.848, 2.608, None),
        (INF, 9.0, (1.62299, 58.11)),
        (INF, 0.324, None),
        (-21.301, 0.72, (1.66547, 55.18)),  # 10
        (17.419, 0.485, None),
        (36.744, 2.0, (1.84666, 23.78)),
        (-23.72, d13, None),  # 13: stop
        (INF, 1.8, None),
        (11.496, 2.0, (1.74993, 45.37)),  # 15
        (-73.174, 3.262, None),
        (11.831, 1.8, (1.6516, 58.44)),
        (-26.925, 0.6, (1.80518, 25.46)),
        (7.009, d19, None),
        (11.933, 1.8, (1.5145, 63.05)),  # 20
        (31.454, d21, None),
        (13.241, 2.15, (1.6968, 55.48)),
        (-13.241, 0.6, (1.7552, 27.52)),
        (-40.391, 0.5, None),
        (INF, 0.9, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7426085B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
