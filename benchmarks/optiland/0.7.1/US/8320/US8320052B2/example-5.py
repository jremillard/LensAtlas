"""US8320052B2/example-5: zoom lens, 13 elements, 14.32 to 41.13 mm, f/3.41 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d19, d22
    1: (14.32, 3.41, 28.46, 3.02, 2.85),
    2: (24.18, 4.62, 14.49, 2.13, 17.76),
    3: (41.13, 6.1, 1.0, 13.7, 19.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.537, -6.9267e-06, -2.58094e-07, 3.82201e-09, -3.19383e-11, 9.17709e-14),
    9: (-0.21, 9.75486e-06, 2.75955e-07, -7.75648e-09, 9.67231e-11, 0.0),
    18: (-2.556, -1.37717e-04, -1.26386e-06, -2.07794e-08, 1.02702e-10, 0.0),
    19: (8.611, -1.77705e-05, -1.046e-06, 2.31812e-10, 0.0, 0.0),
    22: (0.0, 9.6455e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d19, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (274.35, 1.85, (1.7725, 49.6)),  # 1
        (18.714, 1.99, None),
        (26.623, 2.0, (1.58313, 59.38)),
        (12.602, 7.0, None),
        (23.262, 3.0, (1.84666, 23.78)),  # 5
        (39.856, d6, None),
        (-221.014, 3.27, (1.883, 40.76)),
        (-44.875, 1.04, None),
        (15.0, 3.5, (1.497, 81.54)),
        (-65.546, 1.0, (1.91082, 35.25)),  # 10
        (177.982, 1.12, None),
        (INF, 4.71, None),  # 12: stop
        (79.894, 1.0, (1.5927, 35.31)),
        (14.622, 0.4, None),
        (12.452, 4.5, (1.51823, 58.9)),  # 15
        (-11.106, 1.0, (1.57099, 50.8)),
        (26.263, 2.24, None),
        (41.644, 4.14, (1.497, 81.61)),
        (-35.34, d19, None),
        (300.0, 1.0, (1.834, 37.16)),  # 20
        (28.527, 0.55, (1.634, 22.88)),
        (45.162, d22, None),
        (-72.152, 2.9, (1.7859, 44.2)),
        (-33.405, 10.0, None),
        (INF, 4.8, (1.51633, 64.14)),  # 25
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8320052B2/example-5")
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
