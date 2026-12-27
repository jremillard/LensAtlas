"""US8879162B2/example-8: zoom lens, 6 elements, 4.98 to 19.11 mm, f/2.97 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.98, 2.97, 10.84, 2.37, 3.9),
    2: (9.5, 4.18, 4.41, 7.69, 3.55),
    3: (19.11, 6.7, 0.72, 17.94, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.1984e-03, -8.43252e-05, 1.56476e-06, -1.20001e-08),
    2: (0.405, 2.25368e-03, 5.48189e-05, -4.31752e-06, 0.0),
    3: (0.0, -4.43614e-04, 0.0, 0.0, 0.0),
    4: (0.0, -9.95014e-04, -2.7605e-05, 1.4764e-06, -2.0923e-08),
    6: (0.37, -2.52997e-03, 8.77165e-05, -5.70302e-05, 0.0),
    7: (0.0, 1.29034e-04, 1.38889e-04, -5.35032e-05, 0.0),
    12: (0.0, 6.34942e-04, -1.39741e-05, 4.07374e-07, -4.92068e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-13.629, 0.91, (1.43875, 94.93)),  # 1
        (6.447, 1.6, None),
        (11.163, 1.16, (1.63493, 23.9)),
        (14.0, d4, None),
        (INF, 0.74, None),  # 5: stop
        (4.261, 1.34, (1.58313, 59.46)),
        (-13.881, 0.1, None),
        (6.367, 1.2, (1.58313, 59.38)),
        (-43.376, 0.4, (1.64769, 33.79)),
        (2.895, d10, None),  # 10
        (-43.005, 1.57, (1.53071, 55.69)),
        (-7.771, d12, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8879162B2/example-8")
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
