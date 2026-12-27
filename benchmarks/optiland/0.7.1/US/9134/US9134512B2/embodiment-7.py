"""US9134512B2/embodiment-7: zoom lens, 17 elements, 16.81 to 194.13 mm, f/3.32 to 5.66. Optiland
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
    1: (16.81, 3.32, 1.0, 31.64, 2.0, 7.17, 2.02, 38.68),
    2: (47.39, 4.46, 28.34, 16.25, 2.1, 4.76, 1.1, 57.24),
    3: (194.13, 5.66, 55.55, 1.29, 4.34, 0.99, 1.0, 73.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (-1.0, 9.37673e-06, 6.44817e-08, -5.16882e-10),
    21: (-1.0, -2.63449e-05, 4.22269e-08, -2.50996e-10),
}  # fmt: skip


def rows(d5, d13, d17, d20, d27, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (132.3, 2.0, (1.8061, 33.3)),  # 1
        (60.73, 10.5, (1.497, 81.5)),
        (-442.264, 0.1, None),
        (57.694, 6.2, (1.603, 65.4)),
        (293.297, d5, None),  # 5
        (62.842, 1.2, (1.883, 40.8)),
        (17.194, 6.2, None),
        (-44.702, 1.2, (1.883, 40.8)),
        (37.538, 0.1, None),
        (29.115, 4.8, (1.84666, 23.9)),  # 10
        (-43.87, 1.0, None),
        (-28.464, 1.0, (1.603, 65.4)),
        (148.35, d13, None),
        (INF, 1.0, None),  # 14: stop
        (18.675, 3.2, (1.51633, 64.1)),  # 15
        (-33.73, 1.0, (1.83481, 42.7)),
        (1510.611, d17, None),
        (-22.929, 1.13, (1.62041, 60.3)),
        (74.851, 2.25, (1.8061, 33.3)),
        (-115.242, d20, None),  # 20
        (123.011, 3.3, (1.603, 65.4)),
        (-19.574, 0.1, None),
        (111.247, 4.2, (1.497, 81.5)),
        (-18.838, 1.0, (1.8061, 33.3)),
        (-749.449, 0.1, None),  # 25
        (50.0, 3.1, (1.603, 65.4)),
        (-51.026, d27, None),
        (109.537, 2.0, (1.80809, 22.8)),
        (-103.657, 1.1, (1.83481, 42.7)),
        (30.074, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9134512B2/embodiment-7")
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
