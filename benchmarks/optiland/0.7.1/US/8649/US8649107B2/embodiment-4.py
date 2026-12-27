"""US8649107B2/embodiment-4: zoom lens, 7 elements, 18.54 to 34.92 mm, f/4.06 to 5.65. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d11, d13
    1: (18.54, 4.06, 16.676, 4.332, 2.972),
    2: (26.99, 4.88, 7.013, 4.428, 8.663),
    3: (34.92, 5.65, 2.2, 4.501, 14.019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.32893e-06, -2.24458e-08, 1.93285e-10, -3.44752e-13),
    2: (-0.79419, 3.30162e-05, 7.76097e-08, -2.39035e-10, 5.45533e-12),
    6: (0.0, -4.90289e-05, -2.12834e-06, 1.14436e-07, -2.83441e-09),
    7: (0.0, 7.50664e-05, -2.41299e-06, 1.64349e-07, -4.00687e-09),
    12: (0.0, -1.3304e-04, -9.95477e-07, -1.21652e-08, -1.47053e-10),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (71.658, 1.0, (1.85135, 40.1038)),  # 1
        (12.581, 3.647, None),
        (17.019, 1.713, (1.92286, 20.88)),
        (27.24, d4, None),
        (INF, 0.6, None),  # 5: stop
        (11.19, 2.026, (1.61881, 63.8544)),
        (-41.284, 2.872, None),
        (-40.853, 0.8, (1.74077, 27.76)),
        (14.437, 1.863, None),
        (22.414, 3.136, (1.63854, 55.4487)),  # 10
        (-13.414, d11, None),
        (-12.7, 1.0, (1.7433, 49.2208)),
        (-173.166, d13, None),
        (-21723.8, 1.863, (1.80518, 25.4559)),
        (-75.773, 12.5, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8649107B2/embodiment-4")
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
