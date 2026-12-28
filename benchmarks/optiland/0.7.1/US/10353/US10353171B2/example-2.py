"""US10353171B2/example-2: zoom lens, 18 elements, 24.72 to 67.87 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d25, d27, d29, d31
    1: (24.72, 2.91, 41.19, 0.7, 16.79, 1.63, 9.9, 0.91, 18.27),
    2: (47.12, 2.91, 24.66, 14.03, 5.47, 1.82, 9.72, 11.81, 22.71),
    3: (67.87, 2.91, 17.68, 27.17, 2.37, 0.96, 10.57, 14.9, 26.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.41095e-06, 3.45657e-08, -1.07605e-10, 1.58603e-13, -8.57988e-17),
    7: (0.0, -7.83038e-06, 1.45488e-08, 9.28901e-11, -5.25682e-13, 0.0),
    19: (0.0, 2.38855e-05, -1.01986e-08, -1.01928e-11, 4.97492e-14, 0.0),
    25: (0.0, 2.75519e-05, -3.8174e-08, 2.22228e-11, 7.70144e-15, 0.0),
    28: (0.0, 8.71027e-06, -7.1128e-07, 2.97814e-09, -9.93103e-12, -3.41237e-14),
    29: (0.0, 7.65026e-06, -5.84476e-07, 3.80156e-09, -1.61546e-11, 2.91996e-14),
}  # fmt: skip


def rows(d5, d13, d25, d27, d29, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (457.815, 2.1, (1.84666, 23.8)),  # 1
        (102.115, 6.44, (1.7725, 49.6)),
        (1437.112, 0.15, None),
        (58.311, 7.34, (1.7725, 49.6)),
        (182.081, d5, None),  # 5
        (156.913, 1.8, (1.854, 40.4)),
        (19.258, 9.93, None),
        (-40.599, 1.0, (1.53775, 74.7)),
        (25.229, 6.7, (1.85478, 24.8)),
        (-75.996, 3.99, None),  # 10
        (-27.96, 1.55, (1.51742, 52.4)),
        (-22.614, 0.9, (2.001, 29.1)),
        (-44.959, d13, None),
        (INF, 0.5, None),  # 14: stop
        (26.6, 3.79, (1.43875, 94.9)),  # 15
        (76.837, 0.15, None),
        (26.884, 1.0, (1.883, 40.8)),
        (15.319, 10.32, (1.61881, 63.9)),
        (-79.194, 0.96, None),
        (-101.307, 0.9, (1.72047, 34.7)),  # 20
        (20.34, 3.68, (2.001, 29.1)),
        (41.892, 3.51, None),
        (28.473, 0.9, (2.001, 29.1)),
        (17.666, 9.43, (1.72916, 54.7)),
        (-26.848, d25, None),  # 25
        (61.322, 0.8, (1.83481, 42.7)),
        (23.239, d27, None),
        (-25.127, 1.5, (1.854, 40.4)),
        (-69.764, d29, None),
        (-44.62, 3.96, (2.001, 29.1)),  # 30
        (-28.914, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10353171B2/example-2")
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
