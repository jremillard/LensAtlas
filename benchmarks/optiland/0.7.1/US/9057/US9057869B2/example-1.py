"""US9057869B2/example-1: zoom lens, 13 elements, 4.11 to 211.23 mm, f/2.87 to 7.07. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d13, d14, d20, d22, d25
    1: (4.11, 2.87, 0.8, 29.19, 13.49, 2.2, 3.78, 9.03),
    2: (12.54, 4.93, 15.68, 16.41, 0.3, 6.64, 5.93, 15.01),
    3: (211.23, 7.07, 63.9, 0.53, 0.3, 13.22, 14.08, 6.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.190668, -5.52586e-06, 3.05369e-07, -3.33145e-08, 8.54e-10),
    16: (563.494, 1.29451e-04, 3.84312e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (121.795, 1.8, (1.834, 37.2)),  # 1
        (49.164, 6.0, (1.497, 81.5)),
        (-173.017, 0.2, None),
        (42.006, 3.5, (1.59282, 68.6)),
        (125.211, d5, None),  # 5
        (88.754, 1.0, (2.001, 29.1)),
        (8.499, 3.1, None),
        (34.955, 0.7, (1.51633, 64.1)),
        (15.31, 2.0, None),
        (-46.368, 0.7, (1.804, 46.6)),  # 10
        (31.226, 0.2, None),
        (16.99, 1.8, (1.95906, 17.5)),
        (207.278, d13, None),
        (INF, d14, None),  # 14: stop
        (9.436, 3.3, (1.55332, 71.7)),  # 15
        (-138.882, 2.0, None),
        (23.833, 1.3, (1.83481, 42.7)),
        (6.103, 2.9, (1.497, 81.5)),
        (-56.502, 0.3, None),
        (INF, d20, None),  # 20
        (-46.085, 0.7, (1.48749, 70.2)),
        (28.739, d22, None),
        (27.523, 2.3, (1.83481, 42.7)),
        (-12.487, 0.6, (1.84666, 23.8)),
        (-63.058, d25, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9057869B2/example-1")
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
