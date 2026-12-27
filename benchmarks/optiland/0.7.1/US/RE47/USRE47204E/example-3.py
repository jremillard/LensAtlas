"""USRE47204E/example-3: zoom lens, 7 elements, 4.72 to 27.31 mm, f/3.44 to 6.72. Optiland 0.7.1.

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
    1: (4.72, 3.44, 17.52, 3.8, 3.22),
    2: (11.0, 5.08, 5.41, 9.16, 4.23),
    3: (27.31, 6.72, 0.7, 26.9, 2.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.14398e-04, 2.14045e-06, 0.0, 0.0),
    4: (0.0, -4.15289e-04, 7.39897e-06, -2.62628e-07, 0.0),
    6: (0.0, -8.06031e-04, -1.73341e-05, 3.1163e-07, -3.92018e-08),
    7: (0.0, 1.80835e-04, -1.0294e-05, 3.02081e-07, 0.0),
    12: (0.0, 1.30588e-04, 0.0, 0.0, 0.0),
    13: (0.0, -1.79123e-03, 3.08236e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-191.555, 0.5, (1.72916, 54.68)),  # 1
        (6.438, 1.77, None),
        (10.607, 1.71, (1.63493, 23.9)),
        (21.971, d4, None),
        (INF, -0.2, None),  # 5: stop
        (5.593, 1.63, (1.58313, 59.38)),
        (-18.379, 0.1, None),
        (6.991, 1.26, (1.8061, 40.92)),
        (63.116, 0.56, (1.74077, 27.79)),
        (3.586, d10, None),  # 10
        (-55.556, 1.65, (1.53071, 55.69)),
        (-10.515, d12, None),
        (-75.0, 0.4, (1.53071, 55.69)),
        (-31.555, 0.2, None),
        (INF, 0.3, (1.51633, 64.14)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("USRE47204E/example-3")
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
