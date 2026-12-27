"""US8089702B2/embodiment-1: zoom lens, 11 elements, 6.102 to 22.702 mm, f/3.63 to 4.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d13, d17, d20
    1: (6.102, 3.63, 0.397, 6.604, 7.483, 1.333),
    2: (10.493, 3.8, 3.712, 3.289, 4.821, 3.995),
    3: (22.702, 4.77, 6.602, 0.4, 0.602, 8.214),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.508, -7.159e-05, -1.206e-07, 2.892e-08, -2.253e-09),
    6: (-0.149, 2.392e-05, 7.46e-07, -1.927e-08, -1.211e-09),
    7: (0.0, 1.861e-04, 4.409e-06, 1.553e-07, -7.47e-10),
    8: (0.0, -3.101e-04, 9.557e-06, -4.037e-07, 1.495e-07),
    14: (-2.296, -1.136e-04, 6.949e-06, 6.68e-07, 2.631e-08),
    15: (-0.767, 5.28e-05, 5.89e-06, 5.722e-07, 3.392e-08),
    18: (0.0, -2.198e-04, 5.181e-06, -4.126e-07, 1.731e-08),
}  # fmt: skip


def rows(d6, d13, d17, d20):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (42.254, 0.75, (1.92286, 20.9)),  # 1: stop
        (10.891, 1.55, None),
        (INF, 8.1, (1.90366, 42.984)),
        (INF, 0.2, None),
        (10.732, 2.271, (1.6935, 53.2)),  # 5
        (-21.26, d6, None),
        (1012.476, 0.6, (1.85135, 40.1)),
        (6.033, 0.775, None),
        (-41.199, 0.43, (1.883, 40.8)),
        (6.662, 1.486, (1.84666, 23.8)),  # 10
        (-12.712, 0.319, None),
        (-6.765, 0.43, (1.883, 40.8)),
        (-74.846, d13, None),
        (13.03, 1.417, (1.58313, 59.5)),
        (-12.975, 0.2, None),  # 15
        (INF, 1.5, None),
        (INF, d17, None),
        (12.176, 2.799, (1.58313, 59.5)),
        (-6.121, 0.43, (1.71736, 29.5)),
        (-11.911, d20, None),  # 20
        (16.907, 0.43, (2.00069, 25.5)),
        (5.753, 1.66, None),
        (8.669, 1.698, (1.48749, 70.4)),
        (-162.408, 6.252, None),
        (INF, 0.8, (1.5168, 64.2)),  # 25
        (INF, 3.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8089702B2/embodiment-1")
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
