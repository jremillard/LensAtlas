"""US11921268B2/example-2: zoom lens, 22 elements, 14.5 to 34.79 mm, f/1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d13, d20, d22, d25
    1: (14.5, 1.61, 45.59, 1.4, 30.8, 3.42, 23.32),
    2: (21.08, 1.6, 35.08, 25.23, 11.31, 9.2, 13.21),
    3: (34.79, 1.61, 23.04, 49.07, 1.39, 3.73, 4.76),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.12836e-06, -1.76776e-09, 1.38408e-12, -1.01152e-15, 5.82925e-19, -2.06866e-22, 3.21574e-26),
    7: (0.0, -1.58362e-06, 5.06445e-10, -7.59228e-13, 1.03536e-15, -7.63823e-19, 2.63546e-22, -2.57753e-26),
    25: (0.0, 1.37576e-06, 1.69561e-10, -2.50778e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d13, d20, d22, d25):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (626.011, 2.6, (1.804, 46.5)),  # 1
        (33.348, 23.8, None),
        (-91.114, 1.9, (1.76385, 48.5)),
        (91.114, 6.72, None),
        (123.719, 8.34, (1.84669, 23.9)),  # 5
        (-297.027, 6.16, None),
        (121.194, 12.07, (1.59522, 67.7)),
        (-96.137, 8.78, None),
        (830.479, 2.1, (1.80518, 25.4)),
        (56.47, 9.78, (1.43875, 94.7)),  # 10
        (450.779, 0.2, None),
        (117.313, 13.93, (1.713, 54)),
        (-75.611, d13, None),
        (275.974, 1.25, (1.497, 81.5)),
        (42.408, 5.53, None),  # 15
        (-141.902, 1.25, (1.83481, 42.7)),
        (57.249, 4.55, (1.80808, 22.7)),
        (-805.898, 5.59, None),
        (-46.507, 1.25, (1.788, 47.4)),
        (-86.598, d20, None),  # 20
        (-155.375, 1.4, (1.497, 81.5)),
        (585.907, d22, None),
        (INF, 1.0, None),  # 23: stop
        (76.224, 5.58, (1.8061, 40.9)),
        (-271.905, d25, None),  # 25
        (644.257, 2.0, (1.85478, 24.8)),
        (35.305, 14.22, (1.64, 60.1)),
        (-147.891, 0.25, None),
        (112.734, 12.38, (1.89286, 20.4)),
        (-35.275, 1.45, (2.001, 29.1)),  # 30
        (6878.325, 4.22, None),
        (81.219, 9.08, (1.43875, 94.7)),
        (-55.361, 0.25, None),
        (42.959, 5.37, (1.497, 81.5)),
        (334.068, 1.25, (1.85478, 24.8)),  # 35
        (31.307, 4.0, None),
        (56.252, 6.02, (1.6516, 58.5)),
        (-85.016, 1.25, (1.92119, 24)),
        (-308.601, 41.51, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11921268B2/example-2")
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
