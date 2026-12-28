"""US9310592B2/embodiment-2: zoom lens, 25 elements, 17.5 to 119.8 mm, f/2.8 to 3.46. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d18, d22, d26, d29
    1: (17.5, 2.8, 40.22, 0.69, 8.87, 55.59, 15.1),
    2: (50.99, 2.8, 16.18, 48.62, 7.99, 9.29, 14.35),
    3: (119.8, 3.46, 7.04, 69.17, 1.1, 8.65, 1.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (27.5714, 4.7769e-07, 6.21095e-11, -1.74465e-13, 8.53308e-17, -2.19711e-20),
    8: (-6.64629, 4.25413e-07, 8.68166e-11, -6.00335e-14, 7.56688e-18, -7.67527e-22),
}  # fmt: skip


def rows(d18, d22, d26, d29):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (267.08, 3.0, (1.7725, 49.6)),  # 1
        (41.114, 28.67, None),
        (-74.586, 2.4, (1.816, 46.6)),
        (459.103, 0.71, None),
        (176.175, 6.67, (1.92286, 18.9)),  # 5
        (-568.391, 0.88, None),
        (179.309, 9.9, (1.60311, 60.6)),
        (-124.956, 4.5, None),
        (385.96, 9.71, (1.497, 81.5)),
        (-137.992, 2.4, (1.72047, 34.7)),  # 10
        (-203.813, 4.21, None),
        (120.092, 2.2, (1.84666, 23.8)),
        (59.106, 14.59, (1.43875, 94.9)),
        (-1189.63, 0.15, None),
        (454.731, 8.87, (1.43387, 95.1)),  # 15
        (-125.886, 0.15, None),
        (1899.488, 6.27, (1.7725, 49.6)),
        (-138.362, d18, None),
        (79.289, 1.0, (2.001, 29.1)),
        (29.921, 5.95, None),  # 20
        (-83.341, 1.0, (1.7725, 49.6)),
        (74.836, d22, None),
        (65.499, 6.24, (1.738, 32.3)),
        (-51.493, 0.64, None),
        (-42.801, 1.0, (1.497, 81.5)),  # 25
        (1030.031, d26, None),
        (-34.872, 1.0, (1.59522, 67.7)),
        (59.288, 4.14, (1.92286, 18.9)),
        (16227.561, d29, None),
        (INF, 1.5, None),  # 30: stop
        (231.328, 4.75, (1.7725, 49.6)),
        (-81.378, 0.15, None),
        (55.958, 8.17, (1.60311, 60.6)),
        (-51.482, 1.0, (2.00069, 25.5)),
        (-288.996, 17.37, None),  # 35
        (25.939, 7.42, (1.52249, 59.8)),
        (-132.69, 0.15, None),
        (66.214, 1.0, (1.6134, 44.3)),
        (19.917, 3.79, None),
        (26.606, 6.4, (1.497, 81.5)),  # 40
        (-25.131, 0.7, (2.00069, 25.5)),
        (58.14, 17.64, None),
        (107.134, 1.0, (1.883, 40.8)),
        (25.809, 6.48, (1.80518, 25.4)),
        (-86.801, 46.02, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9310592B2/embodiment-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
