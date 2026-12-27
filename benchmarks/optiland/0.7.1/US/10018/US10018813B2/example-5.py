"""US10018813B2/example-5: zoom lens, 10 elements, 5.03 to 24.2 mm, f/1.85 to 2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d19
    1: (5.03, 1.85, 0.3, 19.59, 3.5, 4.88),
    2: (10.7, 2.24, 5.45, 7.83, 4.79, 7.42),
    3: (24.2, 2.83, 13.26, 1.8, 9.27, 8.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -5.60812e-06, 1.47467e-08, -1.27786e-08),
    11: (0.0, -1.12422e-04, -2.83973e-06, 2.92981e-08),
    12: (0.0, 7.31733e-05, -2.82801e-06, 6.43179e-08),
    17: (0.0, 3.19602e-07, 2.81612e-06, 0.0),
    18: (0.0, -1.36174e-04, 4.97578e-07, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (25.744, 0.65, (1.94595, 17.98)),  # 1
        (19.718, 2.55, (1.804, 46.57)),
        (250.0, d3, None),
        (65.024, 0.4, (1.91082, 35.25)),
        (7.193, 3.78, None),  # 5
        (-17.8, 0.4, (1.8061, 40.88)),
        (40.605, 0.4, None),
        (20.93, 1.61, (1.94595, 17.98)),
        (-73.524, d9, None),
        (INF, 0.1, None),  # 10: stop
        (8.465, 1.77, (1.7432, 49.34)),
        (140.514, 0.81, None),
        (9.005, 1.94, (1.83481, 42.71)),
        (583.497, 0.4, (1.84666, 23.78)),
        (5.444, 1.12, None),  # 15
        (26.539, 0.91, (1.497, 81.54)),
        (-40.105, d17, None),
        (11.498, 1.45, (1.52542, 55.78)),
        (52.632, d19, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10018813B2/example-5")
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
