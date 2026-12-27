"""US8503093B2/example-8: zoom lens, 6 elements, 3.63 to 17.11 mm, f/2.75 to 7.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (3.63, 2.75, 43.28, 10.163, 2.602, 0.762873),
    2: (7.88, 4.1, None, 3.389, 6.726, 0.761897),
    3: (17.11, 7.05, None, 0.269, 15.678, 0.75821),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.402, -5.0579e-04, -1.3041e-04, 7.0122e-06, 1.304e-09),
    4: (0.0, -9.5363e-04, -8.6402e-05, 5.5133e-06, 5.3923e-08),
    6: (-0.757, -8.6187e-04, 0.0, 0.0, 0.0),
    7: (-3.5, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 1.0246e-03, -4.4886e-05, 1.3988e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (1000.0, 0.7, (1.755, 52.3)),  # 1
        (4.1278, 1.3, None),
        (9.0001, 1.65, (1.6215, 24.9)),
        (38.3933, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.3229, 1.4, (1.49589, 82.2)),
        (-8.4553, 0.1, None),
        (3.8877, 1.25, (1.816, 45.6)),
        (27.1204, 0.4, (1.85026, 32.4)),
        (2.3579, d10, None),  # 10
        (-78.9226, 1.6, (1.5311, 56)),
        (-7.2924, 1.706, None),
        (INF, 0.71, (1.5168, 64.1)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8503093B2/example-8")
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
