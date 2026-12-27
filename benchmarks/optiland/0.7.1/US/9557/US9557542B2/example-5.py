"""US9557542B2/example-5: zoom lens, 12 elements, 14.86 to 102.47 mm, f/4.35 to 6.42. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d24
    1: (14.86, 4.35, 41.531, 0.5, 23.34, 2.0, 24.36),
    2: (23.78, 4.45, None, 2.97, 13.66, 5.99, 25.43),
    3: (38.65, 4.97, None, 9.34, 7.21, 12.59, 20.89),
    4: (62.43, 5.03, None, 17.05, 2.97, 16.57, 16.89),
    5: (102.47, 6.42, None, 22.49, 0.5, 9.58, 27.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -6.93233e-06, -1.39005e-07, -1.58443e-08, 1.48511e-10),
    10: (0.0, -1.49162e-05, -6.20458e-08, -1.48805e-08, 1.48656e-10),
    15: (-0.097, -3.223e-05, 2.95457e-07, 1.77794e-09, 0.0),
    16: (0.0, 9.64024e-05, 2.74474e-07, 0.0, 0.0),
    23: (0.0, -2.57353e-05, -9.08914e-09, 3.24006e-09, 0.0),
    24: (0.0, -2e-05, -4e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d20, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (64.0, 1.2, (2.00069, 25.46)),  # 1
        (33.967, 0.19, None),
        (34.396, 4.39, (1.72916, 54.68)),
        (184.892, 0.1, None),
        (29.656, 4.02, (1.72916, 54.68)),  # 5
        (101.538, d6, None),
        (88.013, 0.9, (2.0033, 28.27)),
        (10.85, 5.56, None),
        (-29.27, 0.8, (1.85135, 40.1)),
        (93.479, 0.28, None),  # 10
        (29.867, 3.43, (1.94595, 17.98)),
        (-32.003, 0.93, None),
        (-20.444, 0.8, (1.883, 40.76)),
        (-99.281, d14, None),
        (12.424, 3.21, (1.58313, 59.38)),  # 15
        (-38.68, 1.5, None),
        (INF, 1.5, None),  # 17: stop
        (100.0, 0.8, (1.91082, 35.25)),
        (9.831, 3.59, (1.497, 81.61)),
        (-14.656, d20, None),  # 20
        (244.294, 0.8, (1.497, 81.61)),
        (27.928, 0.82, None),
        (315.775, 1.0, (1.52542, 55.78)),
        (58.363, d24, None),
        (INF, 2.66, (1.51633, 64.14)),  # 25
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9557542B2/example-5")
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
