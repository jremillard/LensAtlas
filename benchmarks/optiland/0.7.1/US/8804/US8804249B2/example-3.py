"""US8804249B2/example-3: zoom lens, 10 elements, 4.73 to 22.74 mm, f/1.85 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d19
    1: (4.73, 1.85, 0.3, 17.88, 3.4, 4.65),
    2: (10.0, 2.25, 5.3, 7.24, 4.9, 7.1),
    3: (22.74, 2.85, 13.06, 1.8, 9.65, 8.29),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -5.93545e-05, 2.86778e-07, -2.74981e-08),
    7: (0.0, -6e-05, 0.0, 0.0),
    11: (0.0, -1.8668e-05, -5.50076e-06, 2.53509e-07),
    12: (0.0, 1.79442e-04, -5.24506e-06, 2.66353e-07),
    17: (0.0, 3.58709e-05, 1.71231e-06, 3.87569e-07),
    18: (0.0, -1.28657e-04, 5.07538e-07, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (25.66, 0.6, (1.94595, 17.98)),  # 1
        (19.604, 2.76, (1.804, 46.57)),
        (250.0, d3, None),
        (58.125, 0.4, (1.91082, 35.25)),
        (6.699, 3.84, None),  # 5
        (-21.122, 0.4, (1.8061, 40.88)),
        (23.022, 0.34, None),
        (17.315, 1.69, (1.94595, 17.98)),
        (-98.092, d9, None),
        (INF, 0.1, None),  # 10: stop
        (8.731, 1.68, (1.7432, 49.34)),
        (246.865, 0.79, None),
        (8.537, 2.0, (1.7432, 49.34)),
        (63.403, 0.4, (1.8081, 22.76)),
        (5.608, 1.18, None),  # 15
        (49.163, 0.96, (1.497, 81.54)),
        (-20.321, d17, None),
        (11.313, 1.35, (1.52542, 55.78)),
        (45.455, d19, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-3")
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
