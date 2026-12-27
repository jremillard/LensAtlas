"""US7502172B2/example-10: zoom lens, 7 elements, 6.51 to 18.59 mm, f/3.03 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.51, 3.03, 12.97, 2.3, 2.66),
    2: (10.85, 4.15, 6.84, 6.5, 2.32),
    3: (18.59, 6.0, 2.43, 12.85, 2.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.452, -7.3668e-05, -5.3921e-06, 2.67986e-07, -3.93094e-09),
    2: (1.669, 6.12523e-04, -3.17858e-05, 1.00832e-06, -1.31321e-08),
    3: (0.05, -7.13822e-04, 1.59206e-05, 0.0, 0.0),
    4: (39.707, 1.97205e-03, 8.50652e-05, 0.0, 0.0),
    11: (-2.436, -4.92654e-04, -1.21534e-06, 5.08409e-07, -9.44459e-09),
    12: (-2.062, -2.07213e-03, 6.44774e-05, 1.6431e-07, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-12.342, 0.9, (1.49585, 81.29)),  # 1
        (24.778, d2, None),
        (4.605, 1.53, (1.8061, 40.92)),
        (-19.256, 0.3, None),
        (18.633, 1.08, (1.788, 47.37)),  # 5
        (-18.633, 0.01, (1.56384, 60.67)),
        (-18.633, 0.5, (1.80518, 25.42)),
        (3.297, 0.5, None),
        (INF, d9, None),  # 9: stop
        (-70.515, 2.34, (1.52542, 55.78)),  # 10
        (-6.314, d11, None),
        (-11.608, 1.0, (1.52542, 55.78)),
        (-10.178, 0.13, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.2, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7502172B2/example-10")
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
