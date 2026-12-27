"""US8922906B2/example-3: zoom lens, 25 elements, 31.723 to 82.797 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, d16, d23, d25
    1: (31.723, 2.65, 1.0, 37.599, 15.797),
    2: (56.467, 2.65, 33.329, 8.43, 12.637),
    3: (82.797, 2.65, 49.827, 3.129, 1.44),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    17: (0.0, 4.7073044e-07, 4.2292257e-09, -5.7510268e-11, 4.9498498e-13, -2.5958644e-15, 8.3139756e-18, -1.5803235e-20, 1.6303214e-23, -6.9841776e-27),
}  # fmt: skip


def rows(d16, d23, d25):
    """Surfaces 1 to 49: radius, thickness, (index, Abbe number)."""
    return [
        (149.047, 2.1, (1.755, 52.32)),  # 1
        (43.188, 17.15, None),
        (-83.193, 1.9, (1.788, 47.37)),
        (316.793, 0.3, None),
        (100.74, 7.26, (1.80519, 25.46)),  # 5
        (-559.242, 1.954, None),
        (260.41, 2.54, (1.6398, 34.46)),
        (78.474, 11.23, (1.618, 63.33)),
        (-132.747, 16.449, None),
        (-295.273, 2.52, (1.7495, 35.28)),  # 10
        (62.071, 9.44, (1.497, 81.54)),
        (-224.54, 0.12, None),
        (126.389, 7.86, (1.618, 63.33)),
        (-118.709, 0.12, None),
        (85.085, 3.0, (1.83481, 42.73)),  # 15
        (149.604, d16, None),
        (76.654, 3.0, (1.74, 28.3)),
        (29.36, 7.15, None),
        (-124.258, 1.41, (1.43875, 94.93)),
        (32.941, 5.83, (1.80519, 25.46)),  # 20
        (351.592, 4.59, None),
        (-43.459, 1.0, (1.8, 29.84)),
        (-67.718, d23, None),
        (-53.899, 1.06, (1.43875, 94.93)),
        (-551.301, d25, None),  # 25
        (INF, 2.63, None),  # 26: stop
        (-1000.165, 2.55, (1.65844, 50.88)),
        (-99.514, 0.12, None),
        (45.482, 4.79, (1.84139, 24.56)),
        (24543.64, 0.12, None),  # 30
        (34.599, 7.71, (1.43875, 94.93)),
        (-68.902, 6.5, (1.883, 40.76)),
        (33.804, 2.89, None),
        (32.288, 6.44, (1.497, 81.54)),
        (-50.12, 0.12, None),  # 35
        (62.613, 1.21, (1.84666, 23.78)),
        (18.178, 6.79, (1.51633, 64.14)),
        (-188.944, 1.94, None),
        (-36.668, 1.21, (1.62004, 36.26)),
        (23.014, 9.95, (1.56384, 60.83)),  # 40
        (-23.014, 0.28, None),
        (-21.818, 1.1, (1.51742, 52.43)),
        (33.856, 6.6, None),
        (53.44, 11.7, (1.84139, 24.56)),
        (-127.291, 0.5, None),  # 45
        (INF, 2.0, (1.51632, 64)),
        (INF, 10.0, None),
        (INF, 2.49, (1.51632, 64)),
        (INF, 26.584, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8922906B2/example-3")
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
