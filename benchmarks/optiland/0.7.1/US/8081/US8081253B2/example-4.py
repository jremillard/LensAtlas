"""US8081253B2/example-4: zoom lens, 6 elements, 4.75 to 16.63 mm, f/2.96 to 6.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d13
    1: (4.75, 2.96, 39.08, 12.6, 2.3, 3.24),
    2: (7.51, 3.72, None, 7.11, 5.41, 2.8),
    3: (16.63, 6.16, None, 1.6, 14.09, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.5387e-04, -1.82491e-05, 9.03444e-09, 2.97648e-09),
    2: (0.48, 4.91521e-04, -3.93247e-06, -7.5024e-07, -4.68586e-08),
    6: (-1.448, 1.68446e-03, 5.28303e-06, -1.50101e-05, 1.409e-06),
    7: (0.0, -7.336e-04, 1.2172e-05, 1.45238e-06, 0.0),
    9: (0.0, 3.00679e-03, 3.47555e-04, 0.0, 0.0),
    10: (0.0, -3.3353e-04, 5.44978e-05, 0.0, 0.0),
    13: (-0.522, 8.89558e-05, 3.35121e-05, 2.97775e-07, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-40.267, 0.75, (1.8061, 40.92)),  # 1
        (6.106, 1.88, None),
        (8.717, 1.35, (1.92286, 18.9)),
        (16.0, d4, None),
        (INF, 0.0, None),  # 5: stop
        (3.893, 1.77, (1.55606, 64.53)),
        (-21.375, 0.1, None),
        (6.044, 1.5, (2.10225, 16.8)),
        (3.352, d9, None),
        (-10.0, 0.8, (1.52542, 55.78)),  # 10
        (-12.572, 0.1, None),
        (-34.726, 1.57, (1.52542, 55.78)),
        (-7.254, d13, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8081253B2/example-4")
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
