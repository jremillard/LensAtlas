"""US8836846B2/example-3: zoom lens, 8 elements, 16.32 to 48.5 mm, f/3.6 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d4, d12, d14, d16
    1: (16.32, 3.6, 29.008, 1.5, 2.377, 17.998522),
    2: (26.0, 4.5, 14.867, 2.5, 3.25, 22.693849),
    3: (48.5, 5.74, 1.5, 6.354, 4.229, 28.121659),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.899255, 3.58297e-05, 6.95706e-08, 3.52391e-10, -1.22421e-12),
    5: (0.0, 3.61878e-06, 4.42306e-07, -5.04665e-09, 1.62543e-10),
    6: (0.0, 3.39302e-06, 4.85352e-07, -1.08617e-10, 4.91059e-11),
    11: (0.0, -5.43534e-05, 6.27748e-06, -1.0702e-07, 6.45676e-09),
    12: (0.0, 8.08175e-05, 9.53634e-06, -2.56744e-07, 1.16497e-08),
    13: (0.0, -3.56752e-04, 1.64689e-05, -4.12927e-07, 3.28491e-09),
    14: (0.0, -3.52095e-04, 1.47477e-05, -3.85762e-07, 3.09277e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (251.548, 1.5, (1.83481, 42.72)),  # 1
        (13.133, 4.144, None),
        (19.074, 2.0, (2.00272, 19.32)),
        (28.0, d4, None),
        (12.892, 3.179, (1.59201, 67.02)),  # 5
        (-957.351, 1.2, None),
        (INF, 0.3, None),  # 7: stop
        (10.338, 3.399, (1.497, 81.61)),
        (-21.217, 0.7, (1.83481, 42.72)),
        (9.596, 1.0, None),  # 10
        (11.35, 2.893, (1.59201, 67.02)),
        (-29.241, d12, None),
        (94.059, 0.8, (1.8208, 42.71)),
        (11.307, d14, None),
        (21.122, 2.0, (1.84666, 23.78)),  # 15
        (39.798, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8836846B2/example-3")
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
