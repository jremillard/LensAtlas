"""US8953252B2/example-5: zoom lens, 7 elements, 4.7 to 20.76 mm, f/3.26 to 5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d4, d8, d13, d15
    1: (4.7, 3.26, 0.3, 11.07, 2.03, 3.62),
    2: (12.38, 5.39, 5.27, 5.35, 10.37, 1.0),
    3: (34.83, 6.4, 16.91, 0.1, 13.02, 3.0),
    4: (7.95, 4.53, 1.31, 7.73, 7.73, 1.43),
    5: (20.76, 5.79, 12.09, 2.7, 11.22, 2.23),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 2.98855e-06, 0.0),
    7: (0.0, -6.98711e-04, 0.0),
    8: (0.0, -1.0944e-03, 0.0),
    10: (0.0, -2.27388e-03, -2.85343e-04),
    13: (0.0, 2.30922e-03, 0.0),
    15: (0.0, 1.67799e-04, -2.56969e-06),
}  # fmt: skip


def rows(d4, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (25.423, 0.7, (1.63493, 23.9)),  # 1
        (14.552, 0.5, None),
        (19.178, 2.52, (1.53071, 55.69)),
        (-30.056, d4, None),
        (-27.812, 0.29, (1.816, 46.62)),  # 5
        (5.063, 0.35, None),
        (5.199, 1.67, (1.63493, 23.9)),
        (10.66, d8, None),
        (INF, 0.2, None),  # 9: stop
        (3.23, 1.64, (1.7432, 49.34)),  # 10
        (-57.125, 0.1, None),
        (7.462, 0.7, (1.63493, 23.9)),
        (2.243, d13, None),
        (101.025, 1.25, (1.53071, 55.69)),
        (-9.547, d15, None),  # 15
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8953252B2/example-5")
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
