"""US9500841B2/example-4: zoom lens, 8 elements, 4.75 to 22.85 mm. Optiland 0.7.1.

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
    1: (4.75, 4.0, 19.33, 3.35, 3.33, 1.46),
    2: (10.43, 4.0, 10.19, 1.5, 14.99, 0.79),
    3: (22.85, 4.0, 1.0, 5.27, 20.9, 0.3),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.0, -4.97443e-05, 7.97258e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -4.55525e-04, 6.18182e-07, -1.38791e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -2.29544e-04, -2.4283e-06, 1.04452e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 2.77927e-04, -2.4869e-06, 1.46426e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    18: (-4.937, 4.57419e-04, -1.51141e-05, 0.0, 0.0, 0.0, 0.0, 3.33e+00, 1.46e+00),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-44.931, 0.74, (1.7432, 49.34)),  # 1
        (6.789, 2.21, None),
        (INF, 7.5, (1.816, 46.62)),
        (INF, 0.2, None),
        (17.887, 1.05, (1.92286, 18.9)),  # 5
        (29.293, d6, None),
        (INF, 0.3, None),  # 7: stop
        (7.585, 2.5, (1.497, 81.61)),
        (-14.67, 0.2, None),
        (7.733, 2.26, (1.51633, 64.14)),  # 10
        (-20.202, 0.77, (1.883, 40.76)),
        (6.32, 0.82, None),
        (27.689, 1.44, (1.497, 81.61)),
        (-10.508, d14, None),
        (46.223, 0.5, (1.51633, 64.14)),  # 15
        (7.607, d16, None),
        (-28.813, 1.37, (1.58313, 59.38)),
        (-6.5, d18, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9500841B2/example-4")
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
