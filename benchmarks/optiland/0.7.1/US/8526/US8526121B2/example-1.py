"""US8526121B2/example-1: zoom lens, 14 elements, 3.52 to 34.66 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d9, d17, d18, d24, d27
    1: (3.52, 1.85, 0.59, 26.53, 8.09, 2.0, 5.91),
    2: (15.88, 2.61, 18.44, 8.68, 2.25, 3.82, 9.93),
    3: (34.66, 2.88, 24.8, 2.32, 2.03, 4.5, 9.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.689675, -7.92673e-06, 1.10342e-07, -1.26501e-09),
    23: (-1.03383, -2.31662e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d17, d18, d24, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (-380.702, 1.35, (1.90366, 31.3)),  # 1
        (38.575, 3.15, None),
        (115.168, 3.13, (1.72916, 54.7)),
        (-188.992, 0.18, None),
        (78.282, 1.35, (1.72825, 28.5)),  # 5
        (31.108, 5.13, (1.83481, 42.7)),
        (-601.451, 0.18, None),
        (30.855, 4.04, (1.72916, 54.7)),
        (-1814.505, d9, None),
        (211.256, 0.7, (1.90366, 31.3)),  # 10
        (6.994, 2.38, None),
        (-356.214, 0.6, (1.92286, 18.9)),
        (29.264, 1.63, None),
        (-12.821, 0.6, (1.883, 40.8)),
        (3087.761, 0.2, None),  # 15
        (33.849, 2.4, (1.92286, 18.9)),
        (-16.448, d17, None),
        (INF, d18, None),  # 18: stop
        (10.785, 2.82, (1.58313, 59.4)),
        (-1000.0, 6.35, None),  # 20
        (31.263, 0.6, (1.84666, 23.9)),
        (9.92, 0.6, None),
        (19.406, 2.05, (1.58313, 59.4)),
        (-101.225, d24, None),
        (10.346, 3.5, (1.51633, 64.1)),  # 25
        (-11.86, 0.89, (1.84666, 23.9)),
        (-27.227, d27, None),
        (INF, 0.5, (1.544, 60)),
        (INF, 2.87, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8526121B2/example-1")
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
