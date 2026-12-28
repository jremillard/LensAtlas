"""US8416508B2/table-6: zoom lens, 6 elements, 3.7 to 10.5 mm, f/3.5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d13, d15, d19
    1: (3.7, 3.5, 41.6, 7.733, 2.0, 3.036, 0.000425),
    2: (6.2, 4.7, 26.8, 3.917, 5.428, 3.425, -0.000449),
    3: (10.5, 6.0, 15.5, 0.399, 1.491, 10.88, 0.000488),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 5.741e-04, 1.283e-04, 6.7e-07),
    6: (0.0, -9.27e-03, 1.614e-03, -7.9e-05),
    7: (0.0, -9.48e-03, 1.117e-03, -6.94e-05),
    8: (0.0, -9.5e-04, -5.14e-05, 0.0),
    10: (0.0, -2.507e-03, -1.94e-04, -1.063e-04),
    11: (0.0, 6.909e-03, -1.657e-03, 8.58e-05),
    12: (0.0, 1.667e-03, -2.288e-03, 3.98e-04),
    13: (0.0, 8.5e-05, -4.785e-04, 3.152e-04),
    14: (0.0, -1.305e-03, -3.332e-04, 5.71e-06),
    15: (0.0, -1.46e-03, -2.502e-04, -3e-06),
}  # fmt: skip


def rows(d8, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.5, (1.7725, 49.6)),  # 1
        (5.41, 0.75, None),
        (INF, 4.27, (1.744, 44.9)),
        (INF, 0.1, None),
        (-120.0, 0.5, (1.54358, 55.7)),  # 5
        (4.1, 0.18, None),
        (3.94, 1.15, (1.60641, 27.2)),
        (17.72, d8, None),
        (INF, 0.0, None),  # 9: stop
        (3.62, 2.1, (1.4971, 81.6)),  # 10
        (-4.6, 0.67, None),
        (-120.0, 0.6, (1.60641, 27.2)),
        (4.16, d13, None),
        (-240.0, 1.0, (1.54358, 55.7)),
        (-12.28, d15, None),  # 15
        (INF, 3.6, (1.744, 44.9)),
        (INF, 0.2, None),
        (INF, 0.445, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8416508B2/table-6")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
