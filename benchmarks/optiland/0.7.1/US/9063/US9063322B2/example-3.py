"""US9063322B2/example-3: zoom lens, 11 elements, 5.593 to 55.932 mm, f/3.08 to 5.84. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d10, d14, d19
    1: (5.593, 3.08, 1.0, 14.597, 3.12, 1.092),
    2: (17.687, 4.49, 9.965, 7.158, 3.43, 5.166),
    3: (55.932, 5.84, 17.015, 0.8, 4.878, 7.149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.0071e-03, -1.7854e-05, -1.5312e-06, 3.7732e-08),
    15: (0.0, -7.701e-05, -4.405e-04, 1.8921e-04, -2.285e-05),
    16: (0.0, -2.4944e-03, -9.7573e-04, 4.2773e-04, -6.0655e-05),
}  # fmt: skip


def rows(d5, d10, d14, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (69.48109, 1.0, (2.00069, 25.46)),  # 1
        (32.56906, 3.5, (1.5924, 68.4)),
        (-64.765941, 0.1, None),
        (19.79452, 2.5, (1.5924, 68.4)),
        (55.026576, d5, None),  # 5
        (-98.921349, 0.6, (1.883, 40.8)),
        (6.932365, 2.69, None),
        (-24.865861, 0.6, (1.883, 40.8)),
        (6.542884, 2.2, (1.84666, 23.78)),
        (-50.294642, d10, None),  # 10
        (5.035184, 2.2, (1.497, 81.36)),
        (-6.706341, 0.7, (2.00069, 25.46)),
        (-9.319617, 1.102, None),
        (INF, d14, None),  # 14: stop
        (9.142787, 1.6, (1.50957, 56.36)),  # 15
        (-6.59822, 0.4, None),
        (-3.543152, 0.6, (1.883, 40.8)),
        (5.800275, 1.5, (1.58144, 40.89)),
        (-14.64865, d19, None),
        (INF, 0.9, (1.5168, 64.2)),  # 20
        (INF, 3.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9063322B2/example-3")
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
