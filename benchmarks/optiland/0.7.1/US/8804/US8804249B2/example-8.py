"""US8804249B2/example-8: zoom lens, 9 elements, 6.1 to 23.42 mm, f/2.54 to 3.61. Optiland 0.7.1.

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
    1: (6.1, 2.54, 0.3, 18.0, 7.68, 2.8),
    2: (11.83, 2.94, 4.7, 7.26, 7.52, 5.94),
    3: (23.42, 3.61, 9.99, 1.0, 9.46, 8.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.49352e-05, -1.76219e-06, 4.15814e-08, -7.50001e-10),
    11: (0.0, -1.74611e-04, -8.0758e-07, 9.33392e-08, 0.0),
    12: (0.0, 7.53822e-05, 6.28749e-07, 1.02456e-07, 0.0),
    16: (0.0, -1.6491e-04, 1.37895e-07, 1.17931e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (22.833, 0.7, (1.92286, 18.9)),  # 1
        (19.156, 3.08, (1.6968, 55.53)),
        (410.928, d3, None),
        (119.057, 0.5, (1.883, 40.76)),
        (7.639, 3.8, None),  # 5
        (-24.997, 0.4, (1.7432, 49.34)),
        (54.868, 0.2, None),
        (15.504, 1.4, (1.92286, 18.9)),
        (53.275, d9, None),
        (INF, 0.1, None),  # 10: stop
        (8.577, 1.51, (1.7432, 49.29)),
        (-49.185, 0.1, None),
        (8.243, 1.97, (1.883, 40.76)),
        (105.591, 0.4, (1.8081, 22.76)),
        (4.721, d15, None),  # 15
        (11.79, 1.5, (1.52542, 55.78)),
        (107.953, d17, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-8")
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
