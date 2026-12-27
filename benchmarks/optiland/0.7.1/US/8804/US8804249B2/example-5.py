"""US8804249B2/example-5: zoom lens, 10 elements, 4.76 to 18.36 mm, f/1.85 to 2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d17, d19
    1: (4.76, 1.85, 0.3, 18.29, 2.6, 4.16),
    2: (9.5, 2.24, 5.38, 6.66, 4.22, 6.15),
    3: (18.36, 2.72, 13.61, 1.0, 7.07, 8.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.03129e-04, -2.79476e-06, -9.5195e-08),
    11: (0.0, 2.1225e-04, -4.25624e-06, 0.0),
    17: (0.0, -7.901e-05, 7.01948e-06, 0.0),
    18: (0.0, -1.55276e-04, 1.37635e-06, 8.00882e-09),
}  # fmt: skip


def rows(d2, d8, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (33.163, 2.3, (1.497, 81.54)),  # 1
        (-131.721, d2, None),
        (156.85, 0.4, (1.883, 40.76)),
        (7.583, 3.7, None),
        (-26.034, 0.4, (1.83481, 42.71)),  # 5
        (62.13, 0.1, None),
        (18.528, 1.65, (1.92286, 18.9)),
        (-692.164, d8, None),
        (INF, 0.1, None),  # 9: stop
        (7.397, 1.94, (1.7432, 49.29)),  # 10
        (-68.383, 0.1, None),
        (10.119, 1.86, (1.883, 40.76)),
        (-35.413, 0.4, (1.84666, 23.78)),
        (4.965, 1.65, None),
        (-17.359, 0.4, (1.52518, 61.1)),  # 15
        (84.091, 1.04, (1.7432, 49.29)),
        (-14.821, d17, None),
        (10.692, 1.31, (1.52542, 55.78)),
        (43.348, d19, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-5")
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
