"""US9291799B2/example-9: zoom lens, 9 elements, 3.5 to 9.97 mm, f/2.42 to 4.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d18
    1: (3.5, 2.42, 7.37, 2.21, 1.11),
    2: (5.88, 3.46, 4.26, 0.89, 5.53),
    3: (9.97, 4.69, 0.75, 2.0, 7.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.10887e-04, -1.80526e-05, 0.0, 0.0),
    2: (-0.045, -1.05933e-03, 3.61669e-05, -1.2585e-05, 0.0),
    8: (-3.915, 7.12568e-03, -6.95418e-04, 5.50787e-05, -3.59307e-06),
    9: (-5.0, -4.19834e-04, -2.98233e-05, -1.0848e-05, -1.12836e-07),
    13: (0.0, 1.92644e-03, 3.92004e-04, 0.0, 0.0),
    14: (-5.0, 3.71789e-03, 4.37689e-04, 0.0, 0.0),
    15: (0.0, 1.26632e-03, 3.69974e-04, 0.0, 0.0),
    16: (0.0, 2.73328e-03, 6.50183e-04, 0.0, 0.0),
    17: (0.0, 1.51907e-03, 7.73469e-04, 0.0, 0.0),
    18: (0.0, -9.06073e-04, 2.33247e-04, 1.92356e-05, 0.0),
    19: (0.0, 5e-04, -1e-04, 6.33643e-05, 0.0),
    20: (0.0, 5e-04, 1e-04, 8.08672e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-200.0, 0.4, (1.7432, 49.29)),  # 1
        (3.718, 1.17, None),
        (INF, 4.7, (1.883, 40.8)),
        (INF, 0.36, None),
        (9.176, 0.65, (1.94595, 17.98)),  # 5
        (13.521, d6, None),
        (INF, -0.5, None),  # 7: stop
        (3.726, 1.47, (1.4971, 81.56)),
        (-200.0, 0.5, None),
        (4.272, 0.68, (1.497, 81.54)),  # 10
        (5.404, 0.4, (1.84666, 23.78)),
        (2.915, 0.35, None),
        (5.541, 1.36, (1.53071, 55.69)),
        (-20.888, d14, None),
        (-30.069, 0.83, (1.53071, 55.69)),  # 15
        (-4.382, 0.33, None),
        (-3.648, 0.4, (1.53071, 55.69)),
        (11.604, d18, None),
        (9.134, 0.9, (1.53071, 55.69)),
        (-21.902, 0.3, None),  # 20
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.7, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9291799B2/example-9")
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
