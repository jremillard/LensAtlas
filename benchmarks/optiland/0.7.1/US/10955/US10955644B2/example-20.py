"""US10955644B2/example-20: zoom lens, 22 elements, 152.21 to 389.97 mm, f/4.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d10, d19, d21, d24, d38
    1: (152.21, 4.56, 29.11, 75.02, 4.03, 11.57, 17.23, 28.65),
    2: (238.78, 4.56, 61.87, 37.39, 8.9, 12.07, 16.73, 28.65),
    3: (389.97, 4.56, 95.64, 1.5, 11.02, 5.5, 23.3, 28.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -3.75524e-06, -2.17024e-09, -4.07174e-12),
    21: (0.0, 1.48614e-06, -2.09476e-09, -9.6541e-13),
}  # fmt: skip


def rows(d5, d10, d19, d21, d24, d38):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (182.793, 8.9, (1.48749, 70.23)),  # 1
        (-773.063, 0.4, None),
        (128.644, 3.0, (1.72047, 34.71)),
        (80.92, 11.75, (1.43875, 94.66)),
        (398.021, d5, None),  # 5
        (288.158, 2.2, (1.48749, 70.23)),
        (42.798, 7.1, (1.84666, 23.78)),
        (53.816, 5.61, None),
        (-114.243, 1.8, (1.72916, 54.68)),
        (360.334, d10, None),  # 10
        (54.948, 7.25, (1.744, 44.78)),
        (4333.735, 0.73, None),
        (35.207, 9.32, (1.497, 81.54)),
        (-188.319, 2.53, (1.734, 51.47)),
        (31.337, 6.91, None),  # 15
        (73.418, 2.0, (1.85478, 24.8)),
        (36.736, 4.94, (1.497, 81.54)),
        (70.971, 4.37, None),
        (INF, d19, None),  # 19: stop
        (33.391, 8.93, (1.497, 81.54)),  # 20
        (-71.853, d21, None),
        (2769.769, 1.0, (1.72916, 54.68)),
        (25.306, 2.0, (1.85478, 24.8)),
        (31.785, d24, None),
        (142.096, 1.2, (1.7552, 27.51)),  # 25
        (45.141, 2.9, None),
        (45.692, 4.2, (1.51633, 64.14)),
        (-49.767, 3.0, None),
        (118.585, 2.8, (1.85478, 24.8)),
        (-80.427, 1.0, (1.59282, 68.63)),  # 30
        (47.402, 1.84, None),
        (-101.774, 1.0, (1.7725, 49.6)),
        (45.971, 3.0, None),
        (46.082, 3.7, (1.673, 38.15)),
        (270.819, 30.0, None),  # 35
        (40.511, 6.0, (1.74951, 35.33)),
        (-51.068, 1.5, (1.80518, 25.42)),
        (74.717, d38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10955644B2/example-20")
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
