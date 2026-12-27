"""US9291799B2/example-5: zoom lens, 9 elements, 3.42 to 9.73 mm, f/2.49 to 4.76. Optiland 0.7.1.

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
    1: (3.42, 2.49, 7.21, 1.86, 1.27),
    2: (5.71, 3.5, 4.09, 0.93, 5.32),
    3: (9.73, 4.76, 0.75, 2.5, 7.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.511, -1.22056e-03, 5.50708e-05, -8.77194e-06, 0.0),
    8: (-1.873, 1.62197e-03, 4.50251e-07, -1.60647e-05, 1.64748e-06),
    9: (-5.0, 2.86438e-04, -1.87756e-05, -1.15812e-05, 1.57748e-06),
    13: (0.0, 5.61945e-04, 2.8844e-04, 0.0, 0.0),
    14: (-5.0, 1.37995e-03, 4.52102e-04, 0.0, 0.0),
    16: (0.0, 8.4746e-03, -1.1498e-03, 0.0, 0.0),
    17: (0.0, 6.65787e-03, -7.04108e-04, 0.0, 0.0),
    19: (0.0, -4.18702e-03, 1e-04, 0.0, 0.0),
    20: (0.0, -3e-03, 4.9957e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (200.0, 0.4, (1.72271, 55.03)),  # 1
        (3.178, 1.23, None),
        (INF, 4.7, (1.883, 40.8)),
        (INF, 0.2, None),
        (8.682, 0.8, (1.94595, 17.98)),  # 5
        (12.664, d6, None),
        (INF, -0.5, None),  # 7: stop
        (4.298, 1.52, (1.62851, 59.17)),
        (-23.894, 0.5, None),
        (4.358, 1.06, (1.49739, 81.45)),  # 10
        (20.224, 0.4, (2.0013, 26.74)),
        (3.074, 0.3, None),
        (5.26, 1.25, (1.53367, 55.82)),
        (-11.101, d14, None),
        (306.869, 0.4, (1.53367, 55.82)),  # 15
        (3.817, 0.21, None),
        (4.974, 0.78, (1.63493, 23.9)),
        (9.063, d18, None),
        (11.027, 0.9, (1.53367, 55.82)),
        (-14.936, 0.3, None),  # 20
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.7, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9291799B2/example-5")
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
