"""US12730286B2/example-1: zoom lens, 19 elements, 17.54 to 67.88 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d6, d7, d14, d20, d25, d29, d33
    1: (17.54, 2.91, 72.62, 14.29, 1.0, 20.2, 1.53, 2.57, 1.0),
    2: (23.77, 2.91, 44.66, 11.41, 3.88, 17.75, 1.49, 5.06, 1.28),
    3: (67.88, 2.91, 5.04, -3.05, 18.34, 1.49, 3.65, 19.15, 8.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.79588e-07, -2.27532e-09, 2.92521e-12, -2.13577e-15, 8.8582e-19, -1.44892e-22),
    2: (-0.796207, 1.27192e-06, -9.24583e-10, -6.92163e-12, 2.08893e-14, -2.71465e-17, 1.48411e-20),
    8: (0.0, -3.63424e-06, -2.97745e-09, 1.44009e-11, -3.40286e-14, 2.73183e-17, 0.0),
    9: (0.0, 2.58421e-06, -2.26679e-09, 8.4163e-12, -1.71199e-14, 1.08873e-17, 0.0),
    26: (0.0, -5.59365e-07, 5.88351e-09, -6.10866e-11, 3.18393e-13, -4.95532e-16, 0.0),
    30: (0.0, -6.51081e-06, 1.02555e-08, 2.48159e-11, -3.73842e-13, 1.25642e-15, 0.0),
    31: (0.0, -3.25242e-06, 1.31246e-08, 1.30698e-12, -2.83566e-13, 1.21551e-15, 0.0),
}  # fmt: skip


def rows(d6, d7, d14, d20, d25, d29, d33):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (242.726, 2.8, (1.7645, 49.1)),  # 1
        (29.264, 16.63, None),
        (-102.881, 1.93, (1.59282, 68.6)),
        (165.819, 0.15, None),
        (77.144, 4.03, (1.85478, 24.8)),  # 5
        (206.65, d6, None),
        (INF, d7, None),
        (41.279, 7.23, (1.43875, 94.7)),
        (-451.775, 0.15, None),
        (236.296, 1.65, (1.92286, 20.9)),  # 10
        (55.085, 7.89, (1.5941, 60.5)),
        (-87.978, 0.15, None),
        (83.23, 5.67, (1.76385, 48.5)),
        (-121.202, d14, None),
        (INF, 1.89, None),  # 15: stop
        (1097.825, 0.9, (1.90043, 37.4)),
        (41.859, 4.65, None),
        (-45.079, 0.9, (1.51633, 64.1)),
        (39.006, 3.61, (1.94594, 18)),
        (398.286, d20, None),  # 20
        (94.219, 0.95, (2.00069, 25.5)),
        (25.681, 7.47, (1.59282, 68.6)),
        (-86.884, 0.15, None),
        (44.243, 5.51, (1.72916, 54.7)),
        (-111.09, d25, None),  # 25
        (50.264, 0.1, (1.58946, 30.6)),
        (50.062, 2.94, (1.95906, 17.5)),
        (186.552, 1.1, (1.9165, 31.6)),
        (26.116, d29, None),
        (34.054, 8.25, (1.497, 81.5)),  # 30
        (-69.508, 1.84, None),
        (-147.633, 1.45, (2.0509, 26.9)),
        (45.813, d33, None),
        (44.999, 2.57, (1.48749, 70.2)),
        (74.289, 18.22, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12730286B2/example-1")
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
