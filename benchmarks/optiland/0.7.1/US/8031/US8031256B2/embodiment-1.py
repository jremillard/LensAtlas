"""US8031256B2/embodiment-1: zoom lens, 8 elements, 10.66 to 30.7 mm, f/2.87 to 5.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d13, d15, d17
    1: (10.66, 2.87, 19.6, 8.216, 4.611, 1.845018),
    2: (17.73, 3.85, 9.457, 17.057, 3.458, 1.805575),
    3: (30.7, 5.6, 2.6, 30.49, 1.941, 1.815287),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -4.36401e-05, -3.25193e-08, -1.24322e-09, -1.28479e-11),
    8: (0.0, -5.83542e-05, -9.72397e-07, -9.85293e-09, -3.82243e-11),
    13: (0.0, 3.98093e-04, 1.10969e-06, 2.44889e-07, -1.48418e-08),
    14: (0.0, 8.38274e-05, -1.06067e-06, 8.5596e-09, -2.8655e-11),
    15: (0.0, 1.87976e-04, -2.66297e-06, 2.04079e-08, -7.03426e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (39.741, 1.0, (1.883, 40.8)),  # 1
        (11.287, 4.0, None),
        (53.365, 0.997, (1.618, 63.9)),
        (25.235, 0.9, None),
        (19.4, 1.75, (1.923, 20.9)),  # 5
        (39.412, d6, None),
        (INF, 0.5, None),  # 7: stop
        (10.366, 3.504, (1.851, 40.1)),
        (-11.916, 0.5, (1.6727, 32.2)),
        (9.372, 0.373, None),  # 10
        (7.878, 1.485, (2.00069, 25.5)),
        (4.931, 2.74, (1.694, 53.2)),
        (9.684, d13, None),
        (26.993, 3.3, (1.694, 53.2)),
        (-50.286, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8031256B2/embodiment-1")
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
