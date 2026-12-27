"""US10809505B2/example-9: zoom lens, 8 elements, 3.43 to 10.29 mm, f/2.86 to 4.18. Optiland 0.7.1.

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
    1: (3.43, 2.86, 58.42, 25.08, 2.42, 4.05),
    2: (5.95, 3.5, None, 11.6, 3.67, 6.87),
    3: (10.29, 4.18, None, 1.5, 11.27, 3.8),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -3.98119e-05, 2.21344e-07),
    4: (-2.514, 0.0, 0.0),
    5: (0.0, 9.08045e-05, 2.86969e-07),
    6: (0.0, 5.84778e-05, 1.90485e-07),
    8: (0.0, -5.38736e-05, 5.0482e-06),
    9: (0.0, 7.00302e-05, 5.86825e-06),
    13: (0.0, -1.52456e-03, 2.65514e-05),
    14: (0.0, -1.7834e-03, 2.10737e-05),
    15: (0.0, 6.59352e-04, -9.52922e-06),
    16: (0.0, 1.81712e-03, -3.56457e-05),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (144.104, 1.4, (1.72916, 54.68)),  # 1
        (11.0, 5.22, None),
        (-82.207, 1.8, (1.53071, 55.69)),
        (9.0, 2.52, None),
        (91.792, 2.59, (1.63493, 23.89)),  # 5
        (-28.65, d6, None),
        (INF, 0.5, None),  # 7: stop
        (9.855, 1.13, (1.8061, 40.92)),
        (59.022, 2.98, None),
        (18.257, 0.85, (1.84666, 23.78)),  # 10
        (6.398, 2.04, (1.497, 81.61)),
        (-19.162, d12, None),
        (8.713, 0.85, (1.53071, 55.69)),
        (5.4, d14, None),
        (8.814, 2.22, (1.53071, 55.69)),  # 15
        (-552.033, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-9")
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
