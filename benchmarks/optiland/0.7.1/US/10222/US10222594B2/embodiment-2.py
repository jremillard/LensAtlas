"""US10222594B2/embodiment-2: zoom lens, 17 elements, 16 to 130 mm, f/3.61 to 6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d18, d21, d24, d27, d29, d31
    1: (16.0, 3.61, 0.85, 24.11, 2.85, 2.78, 1.55, 10.41, 0.8, 7.06),
    2: (45.1, 5.63, 15.57, 8.34, 2.11, 3.53, 3.27, 8.7, 17.44, 6.46),
    3: (130.0, 6.49, 42.38, 1.5, 2.95, 2.68, 1.47, 10.5, 22.74, 12.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -4.02487e-05, -1.91839e-07, 4.50566e-09, -3.01189e-11),
    16: (0.0, 4.45744e-05, -1.54609e-07, 5.34939e-09, -2.82301e-11),
    28: (0.0, 1.35785e-05, -5.77007e-07, 1.67623e-09, 0.0),
    29: (0.0, 7.29605e-06, -4.74389e-07, 2.46966e-09, -4.09694e-12),
}  # fmt: skip


def rows(d5, d13, d18, d21, d24, d27, d29, d31):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (90.598, 1.6, (1.91082, 35.3)),  # 1
        (49.39, 7.24, (1.497, 81.5)),
        (3110.925, 0.15, None),
        (47.032, 5.12, (1.59522, 67.7)),
        (333.551, d5, None),  # 5
        (64.496, 1.1, (1.95375, 32.3)),
        (13.123, 6.72, None),
        (-30.219, 0.8, (1.7725, 49.6)),
        (47.606, 0.15, None),
        (27.687, 4.56, (1.84666, 23.9)),  # 10
        (-32.439, 0.88, None),
        (-20.371, 0.85, (1.6968, 55.5)),
        (-68.001, d13, None),
        (INF, 0.7, None),  # 14: stop
        (13.424, 4.69, (1.58313, 59.4)),  # 15
        (-62.764, 0.53, None),
        (25.857, 1.1, (1.83481, 42.7)),
        (13.184, d18, None),
        (33.061, 0.6, (1.90366, 31.3)),
        (12.557, 3.03, (1.6968, 55.5)),  # 20
        (-75.746, d21, None),
        (67.371, 3.29, (1.51633, 64.1)),
        (-13.634, 0.78, (2.00069, 25.5)),
        (-17.618, d24, None),
        (75.645, 1.47, (1.89286, 20.4)),  # 25
        (-91.801, 0.78, (1.74951, 35.3)),
        (15.793, d27, None),
        (-12.973, 1.8, (1.5311, 55.9)),
        (-22.776, d29, None),
        (-80.004, 2.67, (1.762, 40.1)),  # 30
        (-33.995, d31, None),
        (INF, 1.0, (1.544, 60)),
        (INF, 0.97, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10222594B2/embodiment-2")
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
print(json.dumps(out))
