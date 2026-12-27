"""US12730286B2/example-3: zoom lens, 19 elements, 17.51 to 67.89 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d6, d7, d14, d20, d29, d35
    1: (17.51, 2.91, 77.35, 15.55, 1.01, 21.44, 1.75, 17.39),
    2: (24.07, 2.91, 45.76, 12.62, 3.94, 18.83, 5.43, 16.9),
    3: (67.89, 2.91, 4.28, -2.27, 18.83, 1.55, 23.46, 22.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.84619e-07, -1.52564e-09, 2.39357e-12, -1.91408e-15, 7.36468e-19, -1.07382e-22),
    2: (-0.782226, 1.03414e-06, 1.96602e-10, -5.16521e-12, 1.64618e-14, -1.87081e-17, 7.40995e-21),
    8: (0.0, -3.41104e-06, -3.01887e-09, 1.15437e-11, -2.35113e-14, 2.28615e-17, 0.0),
    9: (0.0, 2.01511e-06, -2.72731e-09, 8.30618e-12, -1.61564e-14, 1.7129e-17, 0.0),
    26: (0.0, -2.92776e-07, 2.26837e-09, -1.40921e-11, 9.84176e-14, -1.00831e-16, 0.0),
    30: (0.0, -3.31205e-06, 2.90996e-08, -5.38423e-11, 2.73031e-13, 1.59222e-16, 0.0),
    31: (0.0, 5.45817e-07, 3.40571e-08, -4.07579e-11, 8.18106e-14, 1.11712e-15, 0.0),
}  # fmt: skip


def rows(d6, d7, d14, d20, d29, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (272.405, 2.5, (1.85135, 40.1)),  # 1
        (32.519, 17.04, None),
        (-89.381, 1.93, (1.55032, 75.5)),
        (111.496, 0.15, None),
        (83.02, 5.45, (1.85478, 24.8)),  # 5
        (737.936, d6, None),
        (INF, d7, None),
        (43.486, 7.71, (1.43875, 94.7)),
        (-219.017, 0.15, None),
        (220.776, 1.65, (1.92286, 20.9)),  # 10
        (55.652, 7.79, (1.5941, 60.5)),
        (-98.33, 0.15, None),
        (78.895, 5.67, (1.76385, 48.5)),
        (-142.582, d14, None),
        (INF, 1.88, None),  # 15: stop
        (774.278, 0.9, (1.90043, 37.4)),
        (42.728, 4.11, None),
        (-54.464, 0.9, (1.51633, 64.1)),
        (36.402, 3.4, (1.94594, 18)),
        (188.854, d20, None),  # 20
        (89.992, 0.95, (2.00069, 25.5)),
        (24.701, 7.19, (1.59282, 68.6)),
        (-107.248, 0.15, None),
        (45.599, 5.32, (1.6968, 55.5)),
        (-100.786, 1.61, None),  # 25
        (50.479, 0.1, (1.58946, 30.6)),
        (49.93, 2.8, (1.95906, 17.5)),
        (164.877, 1.1, (1.9165, 31.6)),
        (26.981, d29, None),
        (35.082, 9.74, (1.497, 81.5)),  # 30
        (-99.136, 1.41, None),
        (-361.183, 1.45, (2.0509, 26.9)),
        (41.563, 1.39, None),
        (36.188, 2.34, (1.7725, 49.6)),
        (48.385, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12730286B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
