"""US9134517B2/example-1: zoom lens, 12 elements, 12.62 to 100.96 mm, f/4 to 6.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d21
    1: (12.62, 4.0, 45.75, 0.88, 23.99, 3.27, 6.21),
    2: (35.64, 5.87, None, 15.02, 9.08, 8.2, 14.8),
    3: (100.96, 6.89, None, 33.0, 0.5, 12.07, 16.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -7.12036e-07, -1.71159e-07, -1.97238e-09),
    9: (0.0, -2.79307e-05, -2.70047e-07, -1.73748e-09),
    14: (-1.266, 2.64892e-05, 3.12929e-08, 0.0),
    15: (0.0, 4.69689e-05, -1.2852e-07, 0.0),
    21: (-1.371, 5.1361e-05, -5.40004e-07, 5.51568e-10),
}  # fmt: skip


def rows(d5, d13, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (70.0, 1.2, (1.80518, 25.42)),  # 1
        (41.946, 5.69, (1.497, 81.61)),
        (394.498, 0.29, None),
        (36.955, 4.08, (1.72916, 54.68)),
        (96.144, d5, None),  # 5
        (158.252, 1.0, (1.91082, 35.25)),
        (10.322, 5.49, None),
        (-36.151, 1.0, (1.88202, 37.22)),
        (111.381, 0.61, None),
        (39.405, 3.31, (1.94595, 17.98)),  # 10
        (-31.318, 0.95, None),
        (-22.0, 1.0, (2.001, 29.14)),
        (-59.444, d13, None),
        (13.134, 2.93, (1.58313, 59.38)),
        (-42.869, 2.0, None),  # 15
        (INF, 2.0, None),  # 16: stop
        (24.943, 1.0, (1.90366, 31.32)),
        (8.272, 3.33, (1.497, 81.61)),
        (-24.256, d19, None),
        (-42.337, 1.0, (1.58313, 59.38)),  # 20
        (17.379, d21, None),
        (-156.382, 3.75, (1.61881, 63.85)),
        (-21.762, 13.76, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9134517B2/example-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
