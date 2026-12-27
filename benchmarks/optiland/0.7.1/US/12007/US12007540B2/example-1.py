"""US12007540B2/example-1: zoom lens, 17 elements, 72.159 to 291.5 mm, f/4.11 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d13, d19, d22, d27
    1: (72.159, 4.11, 2.002, 19.161, 13.213, 3.184, 2.531),
    2: (127.952, 5.03, 23.035, 7.113, 6.588, 9.809, 14.33),
    3: (291.5, 5.78, 70.279, 1.535, 14.72, 1.677, 33.066),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    14: (0.0, -3.627654e-06, 1.4623254e-07, -6.0012482e-09, 8.343977e-10, 3.5870086e-11, -7.1670975e-12, -2.5507058e-14),
    15: (0.0, 8.8940965e-06, 1.9637941e-07, -2.432336e-08, 2.7179316e-09, 5.0088597e-12, -1.2343474e-11, 1.5417634e-13),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (152.11324, 2.0, (1.91082, 35.25)),  # 1
        (80.45669, 5.494, (1.48749, 70.44)),
        (1707.06732, 0.15, None),
        (91.53278, 5.457, (1.48749, 70.44)),
        (-1030.38281, d5, None),  # 5
        (71.26382, 1.0, (1.804, 46.53)),
        (34.28371, 5.375, (1.618, 63.33)),
        (-124.58862, 3.236, None),
        (-391.95842, 1.01, (1.804, 46.53)),
        (16.15313, 4.46, (1.84666, 23.78)),  # 10
        (37.05858, 3.824, None),
        (-32.23284, 1.0, (1.83481, 42.74)),
        (-688.18529, d13, None),
        (36.07185, 4.37, (1.51633, 64.06)),
        (-179.85406, 0.15, None),  # 15
        (40.96697, 1.0, (1.71736, 29.52)),
        (21.67391, 7.01, (1.497, 81.54)),
        (-44.26074, 2.005, None),
        (INF, d19, None),  # 19: stop
        (26.77188, 1.0, (1.83481, 42.74)),  # 20
        (17.82445, 4.633, (1.5168, 64.2)),
        (1923.26341, d22, None),
        (41.54363, 1.0, (1.804, 46.53)),
        (13.17343, 2.259, None),
        (-171.69805, 1.01, (1.5168, 64.2)),  # 25
        (11.68002, 2.96, (1.65412, 39.68)),
        (60.72843, d27, None),
        (-65.65681, 2.746, (1.56732, 42.82)),
        (-31.49866, 33.181, None),
        (INF, 2.85, (1.54763, 54.99)),  # 30
        (INF, 1.139, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12007540B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
