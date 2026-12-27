"""US8199412B2/example-3: zoom lens, 11 elements, 5.12 to 24.43 mm, f/4 to 5.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d21, d23
    1: (5.12, 4.0, 37.7, 1.07, 7.86, 9.37, 2.41, 3.1),
    2: (6.96, 4.61, None, 2.64, 6.29, 7.86, 4.13, 2.89),
    3: (10.69, 5.42, None, 5.06, 3.88, 6.08, 5.64, 3.16),
    4: (16.96, 4.74, None, 7.06, 1.85, 3.66, 8.15, 3.07),
    5: (24.43, 5.99, None, 8.14, 0.8, 0.79, 10.44, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.64757e-06, -1.75719e-07, -2.58535e-08, -2.99503e-11),
    6: (0.126, 1.5151e-04, -5.39429e-07, -6.26351e-09, -1.88376e-10),
    8: (0.0, 2.5796e-06, -8.09928e-06, 1.39945e-06, -3.72977e-08),
    9: (0.0, -3.16909e-04, 4.4057e-06, 2.29187e-07, 1.93619e-08),
    14: (0.0, -4.65776e-04, 2.60559e-06, -7.26532e-08, 4.5849e-11),
    15: (0.0, 1.8796e-04, 2.69455e-06, -6.05279e-10, 0.0),
    22: (0.0, 8.34878e-05, 1.55562e-05, -3.05938e-06, 1.1836e-07),
    23: (0.0, 1.73085e-04, -3.84884e-06, -2.40611e-06, 1.12921e-07),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (45.412, 0.7, (2.00069, 25.46)),  # 1
        (10.211, 2.62, None),
        (INF, 8.15, (1.84666, 23.78)),
        (INF, 0.2, None),
        (18.525, 2.75, (1.6935, 53.21)),  # 5
        (-12.193, -0.5, None),
        (INF, d7, None),
        (-10.918, 0.7, (1.8061, 40.92)),
        (26.906, 0.61, None),
        (-46.388, 1.72, (1.92286, 20.88)),  # 10
        (-9.328, 0.47, (1.816, 46.62)),
        (300.524, d12, None),
        (INF, d13, None),  # 13: stop
        (7.032, 2.77, (1.497, 81.54)),
        (-14.045, 0.2, None),  # 15
        (13.624, 3.59, (1.497, 81.54)),
        (-7.326, 0.5, (1.744, 44.78)),
        (-23.826, 0.59, None),
        (15.833, 0.5, (1.90366, 31.32)),
        (4.082, 1.97, (1.48749, 70.23)),  # 20
        (4.954, d21, None),
        (15.665, 1.9, (1.53071, 55.6)),
        (-42.652, d23, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8199412B2/example-3")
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
