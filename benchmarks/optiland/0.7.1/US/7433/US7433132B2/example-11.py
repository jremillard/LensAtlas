"""US7433132B2/example-11: zoom lens, 9 elements, 6.62 to 44.97 mm, f/3.44 to 5.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d8, d14, d16
    1: (6.62, 3.44, 0.3, 12.24, 4.0, 4.84),
    2: (16.87, 4.91, 5.71, 7.9, 12.49, 3.6),
    3: (44.97, 5.01, 11.67, 1.77, 13.1, 2.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-20.755, 1.51899e-05, -2.74484e-08, 3.19103e-11, 1.51082e-13),
    4: (-88.808, 2.72233e-04, -1.0327e-05, 4.99104e-07, -7.03571e-09),
    5: (5.715, 9.76937e-07, -1.52989e-05, 5.01342e-07, -1.25456e-08),
    10: (-3.567, 2.13009e-03, -6.35403e-05, 2.94077e-06, -2.18484e-08),
    11: (10.628, 8.076e-04, 6.73556e-06, 1.75247e-06, 7.93089e-09),
    15: (0.124, 1.29001e-04, 1.04784e-05, -4.85185e-07, 7.93527e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (16.869, 0.8, (1.94595, 17.98)),  # 1
        (13.695, 3.68, (1.59201, 67.07)),
        (-57.815, d3, None),
        (-42.294, 0.7, (1.8061, 40.92)),
        (12.696, 2.08, None),  # 5
        (-11.746, 0.6, (1.883, 40.76)),
        (9.844, 2.01, (1.94595, 17.98)),
        (-13988.729, d8, None),
        (INF, 0.0, None),  # 9: stop
        (5.454, 2.39, (1.497, 81.54)),  # 10
        (-16.944, 0.1, None),
        (6.94, 2.07, (1.762, 40.1)),
        (-6100.501, 0.41, (1.74, 28.3)),
        (3.605, d14, None),
        (17.114, 2.64, (1.5311, 55.91)),  # 15
        (-19.673, d16, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7433132B2/example-11")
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
