"""US12730286B2/example-4: zoom lens, 20 elements, 16.42 to 58.98 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d7, d10, d17, d23, d28, d32, d36
    1: (16.42, 2.91, 64.35, 16.61, 1.03, 22.02, 2.28, 2.1, 18.76),
    2: (22.16, 2.91, 39.3, 14.18, 3.47, 18.5, 1.5, 6.4, 19.14),
    3: (58.98, 2.91, 3.56, 0.29, 17.35, 1.5, 3.14, 21.77, 23.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.43874e-06, -2.70889e-09, 3.04928e-12, -1.79059e-15, 5.27201e-19, -5.36219e-23),
    2: (-1.16092, 2.27368e-06, -1.33805e-09, -4.67404e-12, 1.44861e-14, -1.4517e-17, 5.59238e-21),
    11: (0.0, -2.64544e-06, -5.24547e-10, 1.36897e-11, -3.10043e-14, 4.75764e-17, 0.0),
    12: (0.0, 3.9918e-06, -4.27099e-10, 1.09154e-11, -2.75985e-14, 5.07342e-17, 0.0),
    29: (0.0, -5.93625e-07, 2.28779e-09, -1.61e-11, 1.97658e-13, -3.14293e-16, 0.0),
    33: (0.0, -7.43266e-06, 1.61026e-08, 7.84779e-12, -1.92796e-13, 8.09247e-16, 0.0),
    34: (0.0, -1.55089e-06, 1.89072e-08, 2.52541e-11, -3.09996e-13, 1.05678e-15, 0.0),
}  # fmt: skip


def rows(d7, d10, d17, d23, d28, d32, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (228.923, 2.5, (1.88202, 37.2)),  # 1
        (39.181, 4.57, None),
        (65.537, 1.5, (2.0509, 26.9)),
        (45.608, 13.83, None),
        (-68.067, 1.5, (1.43875, 94.7)),  # 5
        (74.638, 5.87, (1.85478, 24.8)),
        (-7361.584, d7, None),
        (-65.062, 1.1, (1.59282, 68.6)),
        (-156.336, 1.2, None),
        (INF, d10, None),  # 10
        (49.526, 7.34, (1.497, 81.5)),
        (-136.558, 0.15, None),
        (126.472, 1.5, (1.92286, 20.9)),
        (58.251, 7.85, (1.59282, 68.6)),
        (-87.797, 0.15, None),  # 15
        (79.673, 6.53, (1.59282, 68.6)),
        (-90.314, d17, None),
        (INF, 1.87, None),  # 18: stop
        (658.526, 0.9, (1.90043, 37.4)),
        (43.614, 3.54, None),  # 20
        (-72.644, 0.9, (1.51633, 64.1)),
        (33.301, 3.02, (1.94594, 18)),
        (96.339, d23, None),
        (64.813, 0.95, (2.00069, 25.5)),
        (22.985, 7.1, (1.59282, 68.6)),  # 25
        (-107.642, 0.15, None),
        (43.241, 4.85, (1.6968, 55.5)),
        (-114.432, d28, None),
        (65.05, 0.1, (1.58946, 30.6)),
        (67.455, 3.98, (1.95906, 17.5)),  # 30
        (-472.572, 1.1, (1.9165, 31.6)),
        (25.793, d32, None),
        (38.064, 9.48, (1.497, 81.5)),
        (-37.603, 0.15, None),
        (-66.854, 1.45, (2.0509, 26.9)),  # 35
        (104.649, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12730286B2/example-4")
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
