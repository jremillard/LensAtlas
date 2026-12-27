"""US7626766B2/embodiment-10: zoom lens, 11 elements, 5.29 to 50.82 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d14, d20, d22, d26; F/4 is assumed, no result depends on it
    1: (5.29, 4.0, 0.7, 16.2702, 4.8584, 5.3124, 0.871174),
    2: (17.24, 4.0, 9.8346, 6.0545, 7.5841, 12.8018, 0.834129),
    3: (50.82, 4.0, 17.3397, 0.9, 18.8861, 6.6549, 0.898665),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.4789e-04, 2.2706e-07, -2.5419e-08, 5.558e-09),
    18: (0.0, -4.6981e-04, 9.0647e-07, -1.4773e-06, 7.5355e-08),
    21: (0.12112, -6.6715e-05, 1.6658e-06, -1.3639e-07, 3.2548e-09),
}  # fmt: skip


def rows(d5, d14, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (35.114, 0.9, (1.84666, 23.78)),  # 1
        (21.591, 3.7, (1.48749, 70.45)),
        (INF, 0.15, None),
        (24.457, 2.7, (1.7725, 49.65)),
        (109.77, d5, None),  # 5
        (109.77, 0.63, (1.83481, 42.72)),
        (6.258, 4.0645, None),
        (INF, 4.4, (1.7725, 49.65)),
        (INF, 4.4, (1.7725, 49.65)),
        (INF, 0.3275, None),  # 10
        (-20.562, 0.72, (1.60602, 57.44)),
        (13.123, 0.3126, None),
        (22.973, 1.5, (1.84666, 23.78)),
        (-39.342, d14, None),  # 14: stop
        (INF, 0.9, None),  # 15
        (8.045, 1.94, (1.8061, 40.73)),
        (117.856, 1.8917, None),
        (10.924, 2.0, (1.66547, 55.18)),
        (-9.488, 0.58, (1.80518, 25.46)),
        (6.05, d20, None),  # 20
        (11.207, 1.6, (1.51835, 70.33)),
        (36.946, d22, None),
        (10.854, 2.0, (1.48749, 70.45)),
        (-37.672, 2.265, None),
        (INF, 0.9, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7626766B2/embodiment-10")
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
