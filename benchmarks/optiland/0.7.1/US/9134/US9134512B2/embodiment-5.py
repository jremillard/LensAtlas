"""US9134512B2/embodiment-5: zoom lens, 17 elements, 18.54 to 194.17 mm, f/3.45 to 5.66. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d13, d17, d20, d27, d30
    1: (18.54, 3.45, 1.0, 31.3, 2.0, 7.66, 1.61, 43.02),
    2: (50.09, 4.48, 28.01, 16.45, 3.83, 4.33, 1.59, 59.4),
    3: (194.17, 5.66, 55.02, 1.6, 5.65, 1.0, 1.0, 76.33),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, 7.68781e-06, 4.33121e-08, -3.05233e-10),
    21: (0.0, -2.30316e-05, 3.15515e-08, -1.52565e-10),
}  # fmt: skip


def rows(d5, d13, d17, d20, d27, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (111.209, 2.0, (1.8061, 33.3)),  # 1
        (61.478, 9.2, (1.497, 81.5)),
        (-328.477, 0.1, None),
        (54.425, 5.6, (1.497, 81.5)),
        (206.846, d5, None),  # 5
        (82.87, 1.2, (1.883, 40.8)),
        (17.562, 6.2, None),
        (-48.213, 1.2, (1.883, 40.8)),
        (63.063, 0.1, None),
        (32.914, 4.8, (1.84666, 23.9)),  # 10
        (-47.188, 1.0, None),
        (-30.254, 1.0, (1.603, 65.4)),
        (79.574, d13, None),
        (INF, 1.0, None),  # 14: stop
        (19.573, 3.2, (1.51633, 64.1)),  # 15
        (-35.591, 1.0, (1.804, 46.6)),
        (356.624, d17, None),
        (-23.66, 1.13, (1.62041, 60.3)),
        (102.735, 2.25, (1.801, 35)),
        (-89.943, d20, None),  # 20
        (108.954, 3.3, (1.603, 65.4)),
        (-21.06, 0.1, None),
        (112.509, 4.2, (1.497, 81.5)),
        (-19.644, 1.0, (1.8061, 33.3)),
        (-1936.602, 0.1, None),  # 25
        (50.0, 3.1, (1.603, 65.4)),
        (-51.026, d27, None),
        (133.696, 2.0, (1.92286, 18.9)),
        (-203.728, 1.1, (1.883, 40.8)),
        (32.244, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9134512B2/embodiment-5")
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
