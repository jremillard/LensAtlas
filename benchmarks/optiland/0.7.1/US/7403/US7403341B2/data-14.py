"""US7403341B2/data-14: zoom lens, 4 elements, 5.91 to 17.268 mm, f/3.26 to 5.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d4, d8
    1: (5.91, 3.26, 11.08, 8.36),
    2: (11.87, 4.53, 3.78, 13.3),
    3: (17.268, 5.68, 1.51, 17.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.801, 7.68306e-04, -8.82529e-06, 2.19613e-06, -6.85302e-08, 0.0),
    6: (0.047, -5.30379e-04, 2.1854e-04, -7.99714e-05, 1.27635e-05, -7.63108e-07),
    8: (0.0, 3.00085e-03, 4.82212e-04, -1.36755e-04, 3.92413e-05, -3.28147e-06),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (289.049, 1.24, (1.7432, 49.34)),  # 1
        (4.272, 1.35, None),
        (6.53, 1.67, (2.0033, 28.27)),
        (10.551, d4, None),
        (INF, -0.5, None),  # 5
        (4.042, 3.55, (1.497, 81.61)),
        (-6.969, 1.11, (1.58393, 30.21)),
        (-75.231, d8, None),
        (INF, 0.76, (1.54771, 62.84)),
        (INF, 0.5, None),  # 10
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.39, None),  # 12: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7403341B2/data-14")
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
