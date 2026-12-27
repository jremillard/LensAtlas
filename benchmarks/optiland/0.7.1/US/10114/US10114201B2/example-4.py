"""US10114201B2/example-4: zoom lens, 12 elements, 4.394 to 20.876 mm, f/1.65 to 3.52. Optiland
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

POSITIONS = {  # focal length, F-number, d9, d18, d20, d22
    1: (4.3944, 1.65317, 28.6063, 2.1062, 3.8982, 5.895704),
    2: (9.8343, 2.26123, 9.3052, 6.1302, 8.8682, 5.895605),
    3: (20.8758, 3.51569, 2.0012, 9.6858, 23.0109, 5.895137),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 9.12133e-06, -1.92992e-07, 4.91765e-09, -1.66777e-11, 5.53319e-14, -8.76679e-16),
    4: (-0.111833, -2.81504e-05, -5.72615e-07, 9.57864e-10, 1.67073e-10, -2.15488e-12, 9.03303e-16),
    11: (0.0, -3.86172e-05, 1.43505e-08, 1.16467e-09, -2.40201e-11, 0.0, 0.0),
    12: (0.0, 5.56813e-05, -3.23578e-08, 1.71435e-09, -3.19269e-11, 3.0929e-14, 0.0),
    19: (0.0, -1.74893e-03, 6.58093e-05, -1.52022e-06, 1.56548e-08, 0.0, 0.0),
    20: (0.0, -2.04922e-03, 7.30612e-05, -1.86315e-06, 2.02222e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (33.8367, 1.5975, (1.83481, 42.7)),  # 1
        (11.5917, 3.1178, None),
        (14.5977, 1.9973, (1.5436, 56)),
        (9.9994, 7.6506, None),
        (-20.1457, 0.9, (1.48749, 70.4)),  # 5
        (19.9166, 3.9906, (1.92286, 20.9)),
        (-103.7607, 1.7986, None),
        (-21.3108, 0.9, (1.90366, 31.3)),
        (-53.3747, d9, None),
        (INF, 1.0046, None),  # 10: stop
        (14.8911, 4.1047, (1.58313, 59.4)),
        (-51.1938, 3.1595, None),
        (32.0605, 0.697, (1.90366, 31.3)),
        (11.6867, 5.2912, (1.497, 81.6)),
        (-21.7365, 0.1975, None),  # 15
        (25.9176, 0.7079, (1.7725, 49.6)),
        (9.8562, 4.0346, (1.59282, 68.6)),
        (-378.0472, d18, None),
        (18.2519, 0.7264, (1.68893, 31.1)),
        (8.1803, d20, None),  # 20
        (35.419, 2.2182, (1.84666, 23.8)),
        (-37.1385, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10114201B2/example-4")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
