"""US8199412B2/example-6: zoom lens, 12 elements, 5.1 to 24.44 mm, f/4 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d23, d25
    1: (5.1, 4.0, 37.79, 1.07, 8.07, 10.8, 2.43, 3.44),
    2: (6.95, 4.44, None, 3.0, 6.12, 9.3, 4.08, 3.29),
    3: (10.68, 5.31, None, 5.19, 3.97, 6.88, 6.83, 2.96),
    4: (16.97, 4.65, None, 7.5, 1.7, 4.37, 8.87, 3.43),
    5: (24.44, 5.98, None, 8.3, 0.8, 0.8, 12.23, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.15033e-05, 1.17293e-07, -2.05025e-08, -2.99503e-11),
    6: (-0.037, 1.3096e-04, -8.95756e-08, -1.17337e-08, -7.14491e-11),
    8: (0.0, 2.51129e-04, -3.06449e-06, 7.90321e-07, -4.88303e-08),
    9: (0.0, 7.76422e-05, 1.66824e-06, 1.26091e-06, -1.10485e-07),
    16: (0.0, -3.72966e-04, -4.48827e-06, 6.7136e-08, -5.79224e-09),
    17: (0.0, 6.78705e-04, -2.56939e-06, 1.59712e-07, 0.0),
    24: (0.0, -1.41083e-04, 8.58495e-06, -4.74602e-06, 2.04918e-07),
    25: (0.0, -6.0094e-05, -1.81742e-05, -3.0723e-06, 1.55909e-07),
}  # fmt: skip


def rows(d7, d12, d15, d23, d25):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (-578.852, 0.7, (2.00069, 25.46)),  # 1
        (12.873, 2.62, None),
        (INF, 8.15, (1.84666, 23.78)),
        (INF, 0.2, None),
        (17.816, 2.75, (1.6935, 53.21)),  # 5
        (-12.743, -0.5, None),
        (INF, d7, None),
        (-13.471, 0.7, (1.8061, 40.92)),
        (15.029, 0.61, None),
        (132.686, 1.72, (1.92286, 20.88)),  # 10
        (-12.114, 0.48, (1.816, 46.62)),
        (28.087, d12, None),
        (11.844, 1.0, (1.6968, 55.53)),
        (21.386, 0.5, None),
        (INF, d15, None),  # 15: stop
        (5.915, 3.66, (1.497, 81.54)),
        (-9.831, 0.2, None),
        (-24.187, 2.22, (1.497, 81.54)),
        (-10.189, 0.5, (1.72916, 54.68)),
        (25.707, 0.59, None),  # 20
        (5.487, 0.5, (2.00069, 25.46)),
        (3.287, 1.96, (1.58913, 61.14)),
        (4.914, d23, None),
        (18.72, 1.76, (1.53071, 55.6)),
        (-91.975, d25, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8199412B2/example-6")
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
