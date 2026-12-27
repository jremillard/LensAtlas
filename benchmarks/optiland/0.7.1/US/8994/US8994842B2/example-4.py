"""US8994842B2/example-4: zoom lens, 11 elements, 12.24 to 49 mm, f/3.7 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d6, d8, d15, d19
    1: (12.24, 3.7, 6.99, 29.3, 3.35, 6.2),
    2: (24.42, 5.3, 8.57, 12.48, 7.05, 17.74),
    3: (49.0, 6.5, 5.15, 1.56, 17.91, 21.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.038, 1.51388e-05, -2.36861e-07, 5.43905e-10, 3.17027e-12, -1.0979e-14),
    4: (-1.362, 1.64903e-05, -2.47947e-07, -1.45199e-09, 2.34758e-11, -7.1366e-14),
    9: (-0.03, -4.07867e-05, 9.73835e-08, -7.60311e-10, -7.55574e-12, 0.0),
    10: (0.105, 6.16363e-05, 1.23753e-08, -6.60232e-10, -5.26748e-12, 0.0),
    18: (-1.298, 3.4234e-04, -7.03374e-06, 1.43298e-07, -1.25738e-09, 0.0),
    19: (2.157, 3.61155e-04, -6.18631e-06, 1.21453e-07, -1.07047e-09, 0.0),
}  # fmt: skip


def rows(d6, d8, d15, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (39.822, 1.38, (1.788, 47.37)),  # 1
        (18.113, 6.27, None),
        (124.952, 1.93, (1.58253, 59.32)),
        (15.295, 3.4, None),
        (26.854, 4.32, (1.84666, 23.78)),  # 5
        (361.404, d6, None),
        (-20.594, 1.17, (1.741, 52.64)),
        (-64.766, d8, None),
        (15.09, 3.68, (1.58253, 59.32)),
        (-28.524, 1.35, None),  # 10
        (INF, 1.86, None),  # 11: stop
        (83.748, 1.0, (1.91082, 35.25)),
        (11.894, 0.01, (1.56384, 60.67)),
        (11.894, 6.13, (1.497, 81.54)),
        (-18.506, d15, None),  # 15
        (-129.642, 1.0, (1.7725, 49.6)),
        (18.256, 1.57, None),
        (25.188, 2.33, (1.58313, 59.38)),
        (31.337, d19, None),
        (-92.656, 2.48, (1.7552, 27.51)),  # 20
        (-26.208, 11.92, None),
        (INF, 3.5, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8994842B2/example-4")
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
