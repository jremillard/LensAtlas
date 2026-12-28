"""US8159756B2/embodiment-1: zoom lens, 9 elements, 5.16 to 39.11 mm, f/3.36 to 6.06. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d21
    1: (5.16, 3.36, 0.4, 13.85, 5.87, 1.7, 0.6108),
    2: (14.2, 4.35, 7.31, 4.84, 6.65, 5.2, 0.5976),
    3: (39.11, 6.06, 13.54, 0.5, 15.48, 4, 0.6065),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    4: (0.0, -1.4875e-05, -4.4302e-07, 1.4548e-08, -1.563e-10, 0.0),
    8: (-0.78071, -7.0112e-05, -4.9406e-06, 4.3804e-07, 9.6867e-09, 0.0),
    9: (0.0, -3.9409e-05, -7.231e-07, 4.2638e-07, 1.216e-08, 0.0),
    11: (0.0, -0.0014866, -0.00027099, 2.7883e-05, -6.1934e-06, 7.9746e-09),
    12: (0.0, -0.00098425, -0.00021958, 1.2822e-05, -3.5233e-06, 0.0),
    16: (0.0, -0.00028412, 5.5677e-06, -3.8686e-07, 6.7863e-09, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (20.309, 0.6, (1.92286, 20.9)),  # 1
        (13.937, 3.0, (1.8042, 46.5)),
        (133.866, d3, None),
        (49.193, 0.8, (1.8208, 42.7)),
        (5.854, 3.241, None),  # 5
        (-25.739, 0.45, (1.883, 40.8)),
        (15.763, 0.1, None),
        (8.937, 1.355, (2.00178, 19.3)),
        (24.787, d9, None),
        (INF, 0.0, None),  # 10: stop
        (7.537, 1.56, (1.6935, 53.2)),
        (-10.569, 0.108, None),
        (4.248, 1.378, (1.497, 81.6)),
        (60.224, 0.403, (1.90366, 31.3)),
        (3.57, d15, None),  # 15
        (7.758, 1.365, (1.58313, 59.5)),
        (16.717, d17, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.72, None),
        (INF, 0.5, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8159756B2/embodiment-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
