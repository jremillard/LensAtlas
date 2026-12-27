"""US10809505B2/example-1: zoom lens, 8 elements, 3.53 to 12.35 mm, f/1.85 to 2.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (3.53, 1.85, 74.035, 24.98, 2.2, 3.6),
    2: (7.01, 2.29, None, 8.93, 5.48, 4.17),
    3: (12.35, 2.94, None, 1.51, 11.28, 3.87),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.073, -1.15189e-04, 1.85692e-07, -4.07128e-09),
    9: (0.0, 2.30009e-04, -4.84996e-07, 2.84944e-09),
    13: (0.0, -2.82008e-04, 2.32231e-05, 0.0),
    14: (0.0, -7.12837e-04, 2.19498e-05, 0.0),
    15: (0.0, -3.52012e-04, -2.50287e-05, 0.0),
    16: (0.0, 3.52271e-04, -4.65822e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (115.244, 1.2, (1.816, 46.62)),  # 1
        (9.05, 6.46, None),
        (-26.934, 1.0, (1.6516, 58.55)),
        (21.191, 1.5, None),
        (20.344, 2.5, (1.89286, 20.36)),  # 5
        (65.066, d6, None),
        (INF, 0.5, None),  # 7: stop
        (8.865, 3.58, (1.7432, 49.34)),
        (-37.387, 0.97, None),
        (21.431, 0.8, (2.001, 29.13)),  # 10
        (6.094, 4.05, (1.43875, 94.66)),
        (-11.401, d12, None),
        (-39.154, 0.8, (1.53071, 55.69)),
        (14.001, d14, None),
        (15.009, 1.5, (1.53071, 55.69)),  # 15
        (-66.936, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-1")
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
