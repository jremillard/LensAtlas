"""US7236307B2/data-2: zoom lens, 9 elements, 6.1 to 23.18 mm, f/2.84 to 4.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d16, d18
    1: (6.1, 2.84, 1.2, 10.17, 1.88, 3.63),
    2: (10.57, 3.41, 4.68, 3.74, 7.43, 4.57),
    3: (23.18, 4.79, 15.16, 1.5, 22.02, 2.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (72.2943, 8.1508e-05, -3.2708e-07, 1.296e-10),
    15: (0.0, -6.9427e-04, -2.6382e-05, 1.7426e-06),
    16: (-0.017, -2.9664e-04, -2.9948e-05, 1.267e-06),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (35.7, 1.5, (1.84666, 23.78)),  # 1
        (25.49, 4.39, (1.6935, 53.21)),
        (-5428.7, d3, None),
        (434.51, 1.2, (1.7725, 49.6)),
        (6.57, 3.44, None),  # 5
        (20.13, 0.8, (1.57135, 52.95)),
        (7.67, 0.25, None),
        (7.38, 2.28, (1.84666, 23.78)),
        (13.7, d9, None),
        (INF, 1.0, None),  # 10: stop
        (7.33, 3.13, (1.883, 40.76)),
        (-23.95, 0.37, None),
        (-11.17, 1.0, (1.80518, 25.42)),
        (7.46, 0.61, None),
        (-1393.82, 1.8, (1.6935, 53.21)),  # 15
        (-8.72, d16, None),
        (12.6, 4.23, (1.497, 81.54)),
        (-29.76, d18, None),
        (INF, 1.2, (1.51633, 64.14)),
        (INF, 1.56, (1.54771, 62.84)),  # 20
        (INF, 0.6, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7236307B2/data-2")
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
