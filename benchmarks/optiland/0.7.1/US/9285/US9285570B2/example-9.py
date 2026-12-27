"""US9285570B2/example-9: zoom lens, 11 elements, 5.06 to 24.29 mm, f/1.66 to 2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20
    1: (5.06, 1.66, 0.3, 21.19, 3.73, 3.85),
    2: (11.08, 2.11, 6.8, 7.72, 5.16, 6.78),
    3: (24.29, 2.75, 15.76, 1.67, 10.47, 8.25),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -1.31857e-04, -2.6464e-08, -3.53586e-08),
    12: (0.0, 2.94426e-05, 3.87098e-07, -2.11287e-08),
    18: (0.0, -4.19872e-05, 3.8697e-06, -2.50064e-07),
    19: (0.0, -1.00184e-04, 5.05708e-07, -4.91562e-09),
}  # fmt: skip


def rows(d3, d9, d18, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (32.075, 0.6, (1.84666, 23.78)),  # 1
        (23.0, 2.84, (1.72916, 54.68)),
        (-1300.138, d3, None),
        (233.228, 0.7, (1.883, 40.76)),
        (8.384, 4.83, None),  # 5
        (-23.708, 0.6, (1.883, 40.76)),
        (50.71, 0.2, None),
        (23.688, 1.57, (1.92286, 18.9)),
        (-95.265, d9, None),
        (INF, 0.1, None),  # 10: stop
        (9.233, 2.07, (1.8061, 40.92)),
        (7180.221, 0.6, None),
        (8.833, 1.66, (1.883, 40.76)),
        (67.747, 0.4, (1.8081, 22.76)),
        (5.247, 2.2, None),  # 15
        (93.595, 0.4, (1.6398, 34.46)),
        (9.237, 1.37, (1.58313, 59.38)),
        (-52.709, d18, None),
        (10.837, 1.9, (1.52542, 55.78)),
        (70.0, d20, None),  # 20
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9285570B2/example-9")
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
