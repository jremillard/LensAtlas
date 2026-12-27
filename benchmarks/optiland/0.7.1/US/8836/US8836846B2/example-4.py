"""US8836846B2/example-4: zoom lens, 11 elements, 16.49 to 48.51 mm, f/3.61 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d5, d15, d17, d20
    1: (16.49, 3.61, 23.786, 3.781, 2.827, 13.028699),
    2: (28.2, 4.76, 10.034, 5.381, 5.203, 17.946161),
    3: (48.51, 5.77, 0.8, 9.053, 6.405, 25.980942),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0568546, -1.90925e-05, -3.67341e-07, 2.217e-09, -2.45637e-11),
    6: (0.0, -3.84963e-06, -2.05025e-07, 4.04368e-09, -1.14032e-10),
    7: (0.0, 1.39413e-05, -9.38047e-08, -1.17526e-09, -6.38308e-11),
    16: (0.0, -2.25879e-04, 2.11221e-05, -6.03816e-07, 6.85603e-09),
    17: (0.0, -1.5211e-04, 1.71789e-05, -4.68628e-07, 4.78057e-09),
    18: (-2.0, 4.21186e-06, 3.59219e-07, -4.4948e-09, 2.02715e-11),
}  # fmt: skip


def rows(d5, d15, d17, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (112.531, 1.2, (1.881, 40.14)),  # 1
        (13.181, 0.15, (1.5342, 41.73)),
        (12.128, 4.672, None),
        (18.837, 1.798, (2.00272, 19.32)),
        (28.0, d5, None),  # 5
        (12.028, 3.017, (1.59201, 67.02)),
        (-2615.434, 1.0, None),
        (INF, 0.3, None),  # 8: stop
        (9.715, 3.818, (1.497, 81.61)),
        (-23.551, 0.7, (1.83481, 42.72)),  # 10
        (8.082, 1.459, None),
        (15.626, 2.5, (1.48749, 70.45)),
        (-25.435, 0.5, None),
        (29.897, 1.142, (1.48749, 70.45)),
        (253.09, d15, None),  # 15
        (-24.028, 0.8, (1.76802, 49.24)),
        (56.9, d17, None),
        (563.46, 0.15, (1.5342, 41.73)),
        (311.523, 1.7, (1.834, 37.34)),
        (-48.085, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8836846B2/example-4")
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
