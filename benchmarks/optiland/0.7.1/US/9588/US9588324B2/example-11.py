"""US9588324B2/example-11: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d19, d23
    1: (12.4, 1.8, 45.89, 0.5, 5.66, 8.83, 5.91, 0.5),
    2: (21.04, 2.2, None, 7.51, 4.01, 4.28, 4.34, 7.57),
    3: (35.71, 2.42, None, 13.33, 3.5, 0.85, 2.2, 19.04),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 8.34146e-06, -1.00017e-08, -4.26973e-11),
    5: (0.0, -1.35875e-06, 9.16672e-08, 0.0),
    9: (0.0, 2.00032e-05, 7.65388e-08, 0.0),
    12: (0.0, -1.70494e-05, 4.69254e-08, -8.85739e-11),
    13: (0.0, 3.29567e-05, -3.76456e-08, 0.0),
    19: (0.0, 8.88706e-05, 1.05712e-07, 2.16724e-09),
    23: (0.0, -3.81725e-05, 4.56495e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d19, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (44.447, 1.2, (1.92286, 20.88)),  # 1
        (32.825, 6.11, (1.72916, 54.68)),
        (338.148, d3, None),
        (151.424, 0.7, (1.85135, 40.1)),
        (12.784, 5.56, None),  # 5
        (2001.102, 0.7, (1.83481, 42.71)),
        (24.98, 2.87, (1.94595, 17.98)),
        (-206.033, d8, None),
        (-16.048, 0.7, (1.85135, 40.1)),
        (-33.37, d10, None),  # 10
        (INF, 1.2, None),  # 11: stop
        (19.596, 6.67, (1.7432, 49.34)),
        (-31.442, 1.72, None),
        (35.539, 5.59, (1.58313, 59.38)),
        (-16.056, 0.7, (1.92286, 20.88)),  # 15
        (-466.91, 3.62, None),
        (-225.182, 0.7, (1.85135, 40.1)),
        (29.127, 4.46, (1.58313, 59.38)),
        (-17.634, d19, None),
        (-28.396, 2.54, (1.94595, 17.98)),  # 20
        (-17.821, 3.24, None),
        (-14.575, 0.8, (1.85135, 40.1)),
        (-58.395, d23, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-11")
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
