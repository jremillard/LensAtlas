"""US7126762B2/example-1: zoom lens, 9 elements, 6.34 to 36.82 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d19; F/4 is assumed, no result depends on it
    1: (6.34, 4.0, 0.7, 19.619, 5.149, 4.025, 1.104066),
    2: (15.49, 4.0, 11.151, 7.391, 8.458, 5.366, 1.099404),
    3: (36.82, 4.0, 18.059, 1.3, 19.026, 3.906, 1.090618),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.4719e-04, 1.76015e-05, -2.59332e-07, 1.2308e-09),
    7: (0.0, -5.11326e-04, 1.95818e-05, -2.67476e-07, 2.15864e-10),
    13: (0.0, -7.06626e-04, -2.2576e-05, -9.09153e-07, 4.13444e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (28.591, 0.8, (1.84666, 23.78)),  # 1
        (19.732, 2.7, (1.7725, 49.65)),
        (186.014, d3, None),
        (30.265, 1.0, (1.8061, 33.27)),
        (7.881, 2.935, None),  # 5
        (-98.093, 1.1, (1.66547, 55.18)),
        (8.517, 0.72, None),
        (10.136, 2.0, (1.84666, 23.78)),
        (51.123, d9, None),  # 9: stop
        (INF, 0.81, None),  # 10
        (6.485, 1.62, (1.6968, 55.48)),
        (452.791, 1.046, None),
        (9.073, 1.71, (1.66547, 55.18)),
        (-203.752, 0.63, (1.80518, 25.46)),
        (4.878, d15, None),  # 15
        (10.677, 1.935, (1.7433, 49.23)),
        (89.181, d17, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7126762B2/example-1")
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
