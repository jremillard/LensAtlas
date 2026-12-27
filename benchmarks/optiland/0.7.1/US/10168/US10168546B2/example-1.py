"""US10168546B2/example-1: zoom lens, 25 elements, 19 to 95 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, d15, d23, d26
    1: (19.0, 2.7, 0.85, 29.06, 10.2),
    2: (45.6, 2.7, 23.17, 6.8, 10.14),
    3: (95.0, 2.7, 34.58, 4.52, 1.02),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    7: (-18.1514, -3.20929e-07, 3.48941e-11, -1.5321e-14, -4.52383e-17, 1.15875e-19, -8.93768e-23, 2.38146e-26),
    16: (-10.30561, 1.50118e-05, -1.48694e-08, 1.85537e-11, -2.77813e-14, 1.93588e-15, -1.26481e-17, 2.71022e-20),
}  # fmt: skip


def rows(d15, d23, d26):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (138.29, 3.0, (1.7725, 49.6)),  # 1
        (45.835, 23.12, None),
        (-183.064, 2.5, (1.755, 52.3)),
        (113.462, 2.25, None),
        (101.811, 6.95, (1.92286, 20.9)),  # 5
        (336.642, 1.93, None),
        (193.027, 7.71, (1.62041, 60.3)),
        (-320.346, 10.12, None),
        (113.683, 10.53, (1.59522, 67.7)),
        (-263.309, 0.2, None),  # 10
        (131.09, 2.0, (1.84666, 23.8)),
        (48.907, 17.07, (1.43875, 94.9)),
        (-238.46, 0.7, None),
        (84.931, 10.88, (1.7725, 49.6)),
        (-201.858, d15, None),  # 15
        (47.618, 1.2, (2.001, 29.1)),
        (17.463, 7.48, None),
        (-36.79, 0.8, (1.816, 46.6)),
        (67.53, 0.49, None),
        (43.02, 4.9, (2.00069, 25.5)),  # 20
        (-40.983, 1.36, None),
        (-25.444, 0.9, (1.83481, 42.7)),
        (-60.428, d23, None),
        (-27.865, 0.8, (1.64, 60.1)),
        (104.327, 2.65, (1.80809, 22.8)),  # 25
        (-266.605, d26, None),
        (INF, 1.44, None),  # 27: stop
        (6523.184, 3.33, (1.7725, 49.6)),
        (-60.176, 0.2, None),
        (193.508, 3.93, (1.58913, 61.1)),  # 30
        (-62.382, 0.2, None),
        (71.671, 5.65, (1.51633, 64.1)),
        (-42.725, 1.2, (2.00069, 25.5)),
        (1119.204, 0.2, None),
        (25.284, 3.68, (1.51633, 64.1)),  # 35
        (37.804, 18.22, None),
        (64.71, 0.9, (1.95375, 32.3)),
        (18.647, 6.02, (1.80809, 22.8)),
        (-78.387, 1.67, None),
        (84.53, 4.77, (1.43875, 94.9)),  # 40
        (-23.861, 1.0, (1.80518, 25.4)),
        (37.648, 10.18, None),
        (43.559, 7.95, (1.59522, 67.7)),
        (-39.312, 1.2, (1.883, 40.8)),
        (-69.517, 41.36, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10168546B2/example-1")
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
