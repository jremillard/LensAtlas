"""US9188770B2/example-5: zoom lens, 11 elements, 6.07 to 63.12 mm, f/2.83 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d18, d20, d22
    1: (6.07, 2.83, 1.14, 21.95, 2.23, 3.43, 6.15),
    2: (19.53, 2.87, 13.75, 8.33, 8.06, 4.89, 3.65),
    3: (63.12, 2.8, 25.87, 1.62, 8.27, 8.42, 1.58),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.43277e-05, -2.93628e-07, 0.0),
    13: (0.0, -8.11392e-05, 4.69104e-07, 0.0),
    14: (0.0, 1.73834e-04, 0.0, 0.0),
    20: (0.0, 9.08553e-05, 0.0, 0.0),
    22: (0.0, 6.54949e-05, -3.14591e-06, 4.77055e-08),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (42.309, 1.0, (1.84666, 23.78)),  # 1
        (30.655, 4.41, (1.497, 81.54)),
        (-315.262, 0.18, None),
        (25.604, 2.96, (1.497, 81.54)),
        (63.431, d5, None),  # 5
        (204.249, 0.4, (1.883, 40.76)),
        (9.295, 3.07, None),
        (-13.077, 0.4, (1.7725, 49.6)),
        (32.863, 0.35, None),
        (23.126, 1.21, (2.103, 18.05)),  # 10
        (-218.634, d11, None),
        (INF, 0.66, None),  # 12: stop
        (10.479, 2.95, (1.76802, 49.24)),
        (-44.326, 1.37, None),
        (42.445, 0.4, (1.84666, 23.78)),  # 15
        (9.322, 0.84, None),
        (15.027, 3.64, (1.497, 81.54)),
        (-12.418, d18, None),
        (47.678, 0.4, (1.53071, 55.6)),
        (9.948, d20, None),  # 20
        (39.823, 2.18, (1.53071, 55.6)),
        (-19.956, d22, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9188770B2/example-5")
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
