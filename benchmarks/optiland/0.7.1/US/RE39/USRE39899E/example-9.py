"""USRE39899E/example-9: zoom lens, 9 elements, 3.281 to 9.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d3, d8, d9, d14, d16; F/4 is assumed, no result depends on it
    1: (3.281, 4.0, 0.5, 6.03, 3.91, 0.64, 2.983934),
    2: (5.633, 4.0, 3.55, 2.99, 2.44, 1.59, 3.500311),
    3: (9.5, 4.0, 5.78, 0.75, 0.68, 2.27, 4.598175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -6.74025e-04, -3.39527e-05, 6.1749e-06, -3.69154e-07),
    15: (0.0, -1.22978e-03, 2.57259e-04, -5.94053e-05, 5.10256e-05),
}  # fmt: skip


def rows(d3, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (13.782, 0.9, (1.84666, 23.78)),  # 1
        (11.125, 2.64, (1.6968, 55.53)),
        (73.145, d3, None),
        (16.578, 0.6, (1.84666, 23.78)),
        (3.821, 2.97, None),  # 5
        (-16.432, 0.47, (1.58913, 61.14)),
        (4.721, 2.5, (1.84666, 23.78)),
        (36.357, d8, None),
        (INF, d9, None),  # 9: stop
        (6.997, 2.32, (1.58913, 61.3)),  # 10
        (-13.157, 0.1, None),
        (5.948, 2.5, (1.7725, 49.6)),
        (-9.882, 0.45, (1.80518, 25.42)),
        (3.525, d14, None),
        (6.328, 2.5, (1.58913, 61.3)),  # 15
        (-18.262, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("USRE39899E/example-9")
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
