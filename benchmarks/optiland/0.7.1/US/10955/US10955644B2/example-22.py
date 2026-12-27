"""US10955644B2/example-22: zoom lens, 20 elements, 101.99 to 392.06 mm, f/4.08 to 4.58. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d10, d25, d28
    1: (101.99, 4.08, 5.58, 71.76, 6.52, 31.47),
    2: (199.98, 4.31, 60.02, 30.5, 11.66, 26.33),
    3: (392.06, 4.58, 107.02, 1.5, 3.19, 34.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -4.16816e-07, 8.56099e-09, -8.39631e-13),
    24: (0.0, -1.43628e-05, 5.80934e-09, -3.69606e-11),
    25: (0.0, -1.22432e-06, 2.15531e-09, -2.94013e-11),
}  # fmt: skip


def rows(d5, d10, d25, d28):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (172.87, 10.75, (1.43875, 94.66)),  # 1
        (-887.478, 0.2, None),
        (130.635, 5.32, (1.834, 37.16)),
        (85.312, 12.9, (1.43875, 94.66)),
        (678.206, d5, None),  # 5
        (538.042, 2.2, (1.497, 81.54)),
        (37.873, 7.5, (1.85478, 24.8)),
        (49.873, 10.17, None),
        (-81.209, 1.8, (1.72916, 54.68)),
        (507.207, d10, None),  # 10
        (50.315, 6.91, (1.70154, 41.24)),
        (4949.561, 0.5, None),
        (32.171, 7.31, (1.497, 81.54)),
        (162.839, 2.71, None),
        (INF, 2.0, None),  # 15: stop
        (383.614, 4.47, (2.001, 29.13)),
        (22.484, 7.55, (1.497, 81.54)),
        (-326.723, 4.0, None),
        (-162.577, 3.6, (1.801, 34.97)),
        (-25.662, 1.15, (1.72916, 54.68)),  # 20
        (633.523, 0.93, None),
        (-135.76, 1.15, (1.788, 47.37)),
        (69.733, 3.5, None),
        (28.749, 7.0, (1.61881, 63.85)),
        (-52.806, d25, None),  # 25
        (162.828, 1.36, (1.6968, 55.53)),
        (22.05, 2.1, (1.8081, 22.76)),
        (27.748, d28, None),
        (-341.518, 1.0, (1.48749, 70.23)),
        (45.226, 3.38, None),  # 30
        (93.105, 4.5, (1.8081, 22.76)),
        (-33.849, 0.2, None),
        (-40.29, 3.6, (1.85478, 24.8)),
        (-27.124, 1.5, (1.94595, 17.98)),
        (-147.411, 39.5, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10955644B2/example-22")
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
