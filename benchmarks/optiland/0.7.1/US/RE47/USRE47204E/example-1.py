"""USRE47204E/example-1: zoom lens, 6 elements, 4.47 to 25.23 mm, f/3.4 to 6.48. Optiland 0.7.1.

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
    1: (4.47, 3.4, 16.58, 3.5, 2.76),
    2: (11.14, 5.38, 5.04, 10.0, 3.15),
    3: (25.23, 6.48, 0.65, 25.15, 4.23),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -7.56463e-05, 1.64335e-07, 0.0),
    2: (-0.472, -4.34852e-04, -5.25042e-06, 4.37829e-08),
    3: (0.0, -8.08439e-04, 0.0, 0.0),
    4: (0.0, -6.77017e-04, 9.77125e-06, -2.32429e-07),
    6: (0.0, -5.55658e-04, -4.95073e-06, -4.37392e-07),
    7: (0.714, 4.15474e-04, -4.57921e-06, 0.0),
    12: (0.0, 6.86055e-04, -1.83831e-05, 3.46737e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-7122.92, 0.72, (1.75501, 51.16)),  # 1
        (5.291, 1.5, None),
        (8.052, 1.9, (1.63493, 23.9)),
        (21.294, d4, None),
        (INF, -0.2, None),  # 5: stop
        (5.461, 1.6, (1.58313, 59.38)),
        (-18.422, 0.1, None),
        (4.937, 1.62, (1.58313, 59.38)),
        (INF, 0.4, (1.68893, 31.07)),
        (3.025, d10, None),  # 10
        (-135.353, 1.71, (1.53071, 55.69)),
        (-8.875, d12, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("USRE47204E/example-1")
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
