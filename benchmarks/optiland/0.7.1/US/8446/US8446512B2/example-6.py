"""US8446512B2/example-6: zoom lens, 6 elements, 14.4 to 41.47 mm, f/4.12 to 6.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d9, d11
    1: (14.4, 4.12, 31.14, 3.05, 6.41),
    2: (30.24, 5.81, 9.64, 8.7, 13.65),
    3: (41.47, 6.84, 3.4, 13.8, 14.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.76592e-05, -6.27372e-09, 0.0, 0.0),
    6: (-0.897, 1.96475e-04, 9.79131e-07, -8.27903e-09, 0.0),
    9: (0.0, 3.31794e-04, 9.99366e-06, -1.7886e-07, 1.69952e-08),
    11: (0.0, 4.95674e-05, -1.81708e-06, 1.93822e-08, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-75.501, 0.8, (1.72903, 54.04)),  # 1
        (15.336, 2.48, None),
        (19.653, 3.02, (1.84666, 23.78)),
        (38.0, d4, None),
        (INF, 1.0, None),  # 5: stop
        (7.951, 3.4, (1.59201, 67.02)),
        (-68.007, 0.1, None),
        (14.373, 1.25, (1.84666, 23.78)),
        (8.17, d9, None),
        (153.275, 0.8, (1.52542, 55.78)),  # 10
        (15.327, d11, None),
        (-134.602, 3.79, (1.72916, 54.68)),
        (-21.712, 14.09, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8446512B2/example-6")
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
