"""US10809505B2/example-2: zoom lens, 8 elements, 3.43 to 12.01 mm, f/1.84 to 3.27. Optiland 0.7.1.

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
    1: (3.43, 1.84, 65.985, 21.38, 2.4, 3.8),
    2: (6.42, 2.46, None, 9.93, 4.14, 8.01),
    3: (12.01, 3.27, None, 1.5, 11.69, 7.19),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 7.67638e-05, -2.50591e-06, 0.0),
    4: (-0.128, -2.48684e-04, -7.24288e-06, 0.0),
    5: (0.0, -9.65078e-06, -2.91069e-06, 0.0),
    6: (0.0, -6.27705e-05, -1.97747e-06, 0.0),
    8: (0.0, -4.20754e-05, 1.60369e-08, 0.0),
    9: (0.0, 1.38009e-04, -5.03704e-08, 0.0),
    13: (0.0, -1.15901e-03, 1.53246e-05, 0.0),
    14: (0.0, -1.06286e-03, 7.08004e-06, 0.0),
    15: (0.0, 3.753e-04, 7.09008e-10, 0.0),
    16: (0.0, 1.15059e-03, -9.39135e-06, 9.13311e-08),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (85.638, 1.4, (1.6516, 58.55)),  # 1
        (8.0, 6.88, None),
        (-40.057, 1.6, (1.53071, 55.69)),
        (8.0, 2.16, None),
        (23.822, 2.45, (1.63493, 23.89)),  # 5
        (-66.569, d6, None),
        (INF, 0.5, None),  # 7: stop
        (9.546, 2.56, (1.854, 40.39)),
        (-598.662, 1.55, None),
        (17.341, 0.85, (2.00069, 25.46)),  # 10
        (5.756, 4.39, (1.4565, 90.27)),
        (-14.055, d12, None),
        (85.891, 0.85, (1.53071, 55.69)),
        (9.071, d14, None),
        (13.277, 2.86, (1.53071, 55.69)),  # 15
        (-13.247, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-2")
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
