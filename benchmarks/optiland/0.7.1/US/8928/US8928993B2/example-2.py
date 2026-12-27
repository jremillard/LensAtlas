"""US8928993B2/example-2: zoom lens, 9 elements, 5.05 to 19.49 mm, f/1.85 to 2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d16, d18
    1: (5.05, 1.85, 0.35, 18.8, 1.99, 4.46),
    2: (9.42, 2.2, 4.7, 7.73, 3.52, 6.13),
    3: (19.49, 2.73, 13.13, 1.1, 7.19, 7.88),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.62944e-04, -2.85442e-06, -9.83142e-08),
    11: (0.0, 1.52229e-04, -4.19409e-06, 0.0),
    16: (0.0, -1.8393e-05, 3.8717e-06, 0.0),
    17: (0.0, -9.8074e-05, 7.73598e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (32.677, 1.86, (1.59282, 68.63)),  # 1
        (-273.418, d2, None),
        (110.799, 0.4, (1.91082, 35.25)),
        (7.794, 3.32, None),
        (-19.599, 0.4, (1.56732, 42.82)),  # 5
        (47.981, 0.3, None),
        (18.215, 1.42, (1.94595, 17.98)),
        (255.19, d8, None),
        (INF, 0.1, None),  # 9: stop
        (7.622, 1.76, (1.7432, 49.29)),  # 10
        (-502.038, 0.1, None),
        (9.543, 2.41, (1.83481, 42.71)),
        (-55.013, 0.4, (1.84666, 23.78)),
        (4.926, 1.6, None),
        (-24.221, 1.25, (1.6935, 53.21)),  # 15
        (-12.469, d16, None),
        (9.243, 1.58, (1.52542, 55.78)),
        (28.0, d18, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8928993B2/example-2")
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
