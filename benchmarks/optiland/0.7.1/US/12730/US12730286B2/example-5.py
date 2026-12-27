"""US12730286B2/example-5: zoom lens, 16 elements, 17.52 to 68.99 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d6, d7, d14, d20, d25, d28, d30
    1: (17.52, 2.91, 87.17, 18.86, 1.05, 16.87, 1.92, 5.16, 22.47),
    2: (24.12, 2.91, 53.22, 16.11, 3.8, 14.83, 1.48, 7.63, 23.47),
    3: (68.99, 2.91, 1.42, 0.58, 19.33, 1.97, 4.41, 17.56, 29.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -9.88189e-07, 1.63077e-09, -1.2439e-12, 6.67679e-16, -2.20682e-19, 3.24067e-23),
    2: (-1.00673, 3.23801e-07, 2.62211e-09, -4.26933e-12, 9.5218e-15, -8.85461e-18, 3.48626e-21),
    8: (0.0, -6.30975e-06, -5.82447e-09, -1.1189e-11, 2.02099e-14, -4.32829e-17, 0.0),
    9: (0.0, -1.05071e-06, -5.74042e-09, -8.4545e-12, 1.29702e-14, -2.55556e-17, 0.0),
    16: (0.0, -5.90962e-06, -7.91607e-10, 9.2204e-11, -2.63221e-13, 6.87268e-16, 0.0),
    17: (0.0, -7.61281e-06, -6.31343e-09, 3.92965e-11, 2.49278e-13, 0.0, 0.0),
    28: (0.0, 1.85586e-06, -9.20718e-09, 2.57022e-12, -7.13584e-14, 0.0, 0.0),
    30: (0.0, -1.36639e-06, -9.02289e-09, 1.92711e-11, -2.57563e-15, -5.46607e-17, 0.0),
}  # fmt: skip


def rows(d6, d7, d14, d20, d25, d28, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (205.213, 2.5, (1.85135, 40.1)),  # 1
        (32.518, 19.1, None),
        (-82.997, 1.5, (1.59282, 68.6)),
        (125.653, 0.15, None),
        (93.156, 5.79, (1.85478, 24.8)),  # 5
        (-4712.977, d6, None),
        (INF, d7, None),
        (66.15, 9.1, (1.43875, 94.7)),
        (-127.84, 0.15, None),
        (70.012, 1.5, (1.92286, 20.9)),  # 10
        (49.544, 10.62, (1.497, 81.5)),
        (-76.54, 0.15, None),
        (113.375, 5.4, (1.59282, 68.6)),
        (-113.3, d14, None),
        (INF, 1.84, None),  # 15: stop
        (313.021, 1.8, (1.58313, 59.4)),
        (38.446, 3.2, None),
        (-87.198, 0.9, (1.56883, 56.4)),
        (31.057, 2.26, (1.94594, 18)),
        (54.694, d20, None),  # 20
        (59.498, 0.95, (2.00069, 25.5)),
        (21.882, 6.09, (1.53775, 74.7)),
        (-76.051, 0.15, None),
        (31.999, 4.99, (1.59282, 68.6)),
        (-105.668, d25, None),  # 25
        (82.106, 2.79, (1.95906, 17.5)),
        (-193.405, 1.5, (1.9165, 31.6)),
        (24.204, d28, None),
        (46.837, 4.07, (1.497, 81.5)),
        (137.054, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12730286B2/example-5")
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
