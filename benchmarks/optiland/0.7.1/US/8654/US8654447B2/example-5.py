"""US8654447B2/example-5: zoom lens, 11 elements, 5.13 to 27.71 mm, f/3.8 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d11, d14, d17, d20
    1: (5.13, 3.8, 0.6, 7.21, 13.71, 3.14, 1.93),
    2: (12.0, 4.6, 4.79, 3.02, 7.41, 5.3, 6.08),
    3: (27.71, 6.0, 7.3, 0.5, 1.44, 7.3, 10.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.67439e-05, 4.10716e-07, -7.43738e-09, -6.37897e-10),
    6: (0.0, 7.87668e-05, 8.34205e-07, -2.04326e-08, -1.97789e-10),
    7: (0.0, 6.39087e-04, 6.64459e-06, 8.5739e-08, 0.0),
    8: (0.0, -1.77657e-04, 6.69729e-06, 2.82839e-06, 0.0),
    12: (0.0, 7.99065e-04, -2.28138e-05, 1.39836e-05, -3.21881e-07),
    13: (0.0, 9.51938e-04, -7.71503e-06, 1.16142e-05, -8.07058e-08),
    15: (0.0, -1.89871e-04, 5.37175e-07, -7.5324e-08, 1.11305e-09),
    20: (0.0, 5.33973e-04, 2.31184e-05, -1.24374e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d17, d20):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (-74.688, 0.8, (2.00178, 19.32)),  # 1
        (18.062, 0.9, None),
        (INF, 8.4, (1.90366, 31.31)),
        (INF, 0.3, None),
        (13.524, 2.41, (1.85135, 40.1)),  # 5
        (-19.76, d6, None),
        (-11.691, 0.5, (1.864, 40.58)),
        (8.143, 0.94, None),
        (-26.513, 0.45, (1.883, 40.8)),
        (10.984, 1.07, (1.92286, 18.9)),  # 10
        (150.986, d11, None),
        (14.107, 1.06, (1.6779, 55.34)),
        (-24.947, 0.19, None),
        (INF, d14, None),  # 14: stop
        (10.009, 2.8, (1.58913, 61.25)),  # 15
        (-9.42, 0.54, (1.84666, 23.78)),
        (-14.973, d17, None),
        (24.934, 0.5, (2.00069, 25.46)),
        (4.813, 1.98, (1.4971, 81.56)),
        (11.187, d20, None),  # 20
        (38.472, 2.4, (1.91082, 35.25)),
        (-14.89, 3.38, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),  # 25
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8654447B2/example-5")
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
