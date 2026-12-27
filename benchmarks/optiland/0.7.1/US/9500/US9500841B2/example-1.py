"""US9500841B2/example-1: zoom lens, 8 elements, 5.1 to 19.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d16, d18; F/4 is assumed, no result depends on it
    1: (5.1, 4.0, 18.67, 4.72, 3.02, 1.17),
    2: (10.09, 4.0, 10.28, 3.01, 13.63, 0.66),
    3: (19.89, 4.0, 1.0, 5.33, 20.96, 0.3),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.0, -7.76207e-05, 1.07789e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -6.11238e-04, 8.19472e-07, -9.3422e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.32252e-04, -1.0512e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 2.00471e-04, -1.41408e-06, 1.61251e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 3.408e-04, -1.74875e-05, 1.1955e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 3.66164e-04, -2.04341e-05, 1.51914e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    18: (-0.643, 3.79772e-03, -1.76528e-04, 5.12058e-06, 0.0, 0.0, 0.0, 3.02e+00, 1.17e+00),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-19.996, 0.88, (1.6935, 53.21)),  # 1
        (7.242, 2.04, None),
        (INF, 8.8, (1.83481, 42.71)),
        (INF, 0.83, None),
        (30.343, 1.88, (1.84666, 23.78)),  # 5
        (314.221, d6, None),
        (INF, 0.3, None),  # 7: stop
        (8.846, 3.01, (1.497, 81.61)),
        (-19.703, 0.2, None),
        (12.828, 2.12, (1.51633, 64.14)),  # 10
        (-40.316, 1.84, (1.883, 40.76)),
        (7.472, 0.6, None),
        (10.995, 2.64, (1.497, 81.61)),
        (-13.641, d14, None),
        (32.583, 0.8, (1.52542, 55.78)),  # 15
        (7.0, d16, None),
        (177.038, 2.31, (1.52542, 55.78)),
        (-5.8, d18, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9500841B2/example-1")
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
