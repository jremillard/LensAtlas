"""US8325423B2/example-10: zoom lens, 11 elements, 6.07 to 18.77 mm, f/1.85 to 2.37. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21
    1: (6.07, 1.85, 0.3, 21.11, 3.12, 5.19),
    2: (12.74, 2.18, 7.65, 6.47, 6.34, 6.79),
    3: (23.52, 2.53, 15.93, 1.1, 11.96, 6.04),
    4: (8.23, 1.98, 3.02, 13.93, 4.32, 5.78),
    5: (18.77, 2.37, 13.0, 2.52, 9.12, 6.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.39775e-05, -5.89083e-07, -3.00001e-09, -4.86913e-11),
    7: (0.0, -9.60358e-05, -8.97426e-07, -1.12664e-08, 9.31137e-11),
    11: (0.0, 5.78306e-07, -2.26619e-07, -3.05673e-09, 0.0),
    12: (0.0, 1.0374e-04, -2.68617e-07, 0.0, 0.0),
    19: (0.0, 1.30548e-05, -2.48736e-08, -5.88997e-08, 0.0),
    20: (0.0, -3.17374e-05, -8.92951e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (31.866, 1.0, (1.94595, 17.98)),  # 1
        (24.559, 3.71, (1.816, 46.62)),
        (174.804, d3, None),
        (60.047, 1.0, (1.883, 40.76)),
        (8.506, 5.02, None),  # 5
        (-37.235, 0.8, (1.58313, 59.38)),
        (14.856, 1.33, None),
        (23.081, 2.1, (2.00069, 25.46)),
        (-193.679, d9, None),
        (INF, 0.5, None),  # 10: stop
        (12.728, 2.1, (1.7432, 49.34)),
        (-166.062, 0.0, None),
        (INF, 0.1, None),
        (8.533, 2.26, (1.64, 60.08)),
        (18.398, 0.7, (1.72825, 28.46)),  # 15
        (6.251, 2.21, None),
        (-39.806, 0.7, (1.68893, 31.07)),
        (14.82, 2.58, (1.497, 81.54)),
        (-10.625, d19, None),
        (11.681, 2.5, (1.497, 81.61)),  # 20
        (65.043, d21, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.01, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8325423B2/example-10")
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
