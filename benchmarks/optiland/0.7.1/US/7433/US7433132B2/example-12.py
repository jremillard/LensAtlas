"""US7433132B2/example-12: zoom lens, 9 elements, 6.68 to 45.16 mm, f/3.36 to 5.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d8, d14, d16
    1: (6.68, 3.36, 0.3, 12.85, 3.3, 5.39),
    2: (16.98, 4.91, 5.32, 7.83, 12.5, 4.14),
    3: (45.16, 5.08, 11.9, 1.78, 13.6, 3.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-14.625, 1.26268e-05, 2.89083e-09, -5.21489e-10, 3.54481e-12),
    4: (-123.195, -1.13231e-05, -1.61794e-06, 2.27459e-07, -3.24892e-09),
    5: (4.125, 8.01581e-05, -1.19119e-05, 1.8016e-07, 1.16109e-08),
    10: (-2.714, 1.47977e-03, -2.7813e-05, 4.58287e-07, -4.11026e-09),
    11: (7.374, 5.6061e-04, 1.44138e-08, 5.31566e-07, 4.29532e-09),
    15: (0.183, 4.69985e-05, 8.18509e-06, -4.46999e-07, 8.5167e-09),
    16: (0.183, -4.69985e-05, -8.18509e-06, 4.46999e-07, -8.5167e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (18.182, 0.9, (1.94595, 17.98)),  # 1
        (14.569, 3.48, (1.59201, 67.07)),
        (-52.115, d3, None),
        (-34.097, 0.7, (1.8061, 40.92)),
        (14.105, 2.22, None),  # 5
        (-13.219, 0.6, (1.883, 40.76)),
        (10.602, 1.93, (1.94595, 17.98)),
        (INF, d8, None),
        (INF, 0.0, None),  # 9: stop
        (5.288, 2.43, (1.497, 81.54)),  # 10
        (-17.296, 0.1, None),
        (7.329, 2.0, (1.762, 40.1)),
        (INF, 0.41, (1.71736, 29.52)),
        (3.564, d14, None),
        (22.281, 2.44, (1.58313, 59.38)),  # 15
        (-22.281, d16, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7433132B2/example-12")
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
