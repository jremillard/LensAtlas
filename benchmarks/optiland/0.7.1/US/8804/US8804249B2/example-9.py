"""US8804249B2/example-9: zoom lens, 9 elements, 5.91 to 28.36 mm, f/2.58 to 4.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17
    1: (5.91, 2.58, 0.3, 18.0, 7.01, 3.6),
    2: (12.94, 3.29, 5.33, 6.19, 7.31, 7.57),
    3: (28.36, 4.03, 13.71, 1.0, 11.26, 8.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.81414e-05, -1.43485e-06, 2.68348e-08, -5.55413e-10),
    11: (0.0, -1.45898e-05, 3.03e-06, 5.19464e-07, 0.0),
    12: (0.0, 3.0016e-04, 5.34465e-06, 7.73346e-07, 0.0),
    16: (0.0, -1.48328e-04, 9.66244e-07, -1.64796e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (24.285, 0.7, (1.92286, 18.9)),  # 1
        (19.5, 3.08, (1.72916, 54.68)),
        (227.353, d3, None),
        (74.293, 0.5, (1.883, 40.76)),
        (7.402, 4.1, None),  # 5
        (-22.919, 0.4, (1.7432, 49.34)),
        (53.882, 0.2, None),
        (16.288, 1.4, (1.94595, 17.98)),
        (60.308, d9, None),
        (INF, 0.1, None),  # 10: stop
        (8.262, 2.5, (1.7432, 49.29)),
        (-66.482, 0.1, None),
        (7.052, 1.49, (1.883, 40.76)),
        (17.757, 0.4, (1.92286, 20.88)),
        (4.803, d15, None),  # 15
        (12.667, 1.4, (1.52542, 55.78)),
        (107.953, d17, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-9")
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
