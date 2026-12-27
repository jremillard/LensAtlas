"""US10809505B2/example-5: zoom lens, 8 elements, 3.43 to 12 mm, f/2.83 to 4.58. Optiland 0.7.1.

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
    1: (3.43, 2.83, 65.605, 23.15, 2.45, 3.81),
    2: (6.42, 3.46, None, 9.21, 5.46, 4.13),
    3: (12.0, 4.58, None, 1.5, 11.78, 3.8),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0, -9.13858e-05, 4.5339e-07),
    9: (0.0, 3.47611e-04, 1.46303e-06),
    13: (0.0, -2.75651e-03, 9.67312e-05),
    14: (0.0, -3.7192e-03, 8.13209e-05),
    15: (0.0, 1.42758e-03, -3.35558e-05),
    16: (0.0, 2.45893e-03, -1.97898e-05),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (31.592, 1.2, (1.883, 40.76)),  # 1
        (9.004, 7.06, None),
        (-37.634, 1.0, (1.72916, 54.68)),
        (14.488, 2.0, None),
        (16.122, 3.0, (1.92286, 18.9)),  # 5
        (35.733, d6, None),
        (INF, 0.5, None),  # 7: stop
        (7.403, 3.27, (1.7432, 49.34)),
        (172.057, 0.73, None),
        (22.593, 0.8, (1.90366, 31.32)),  # 10
        (5.0, 2.3, (1.497, 81.61)),
        (-12.266, d12, None),
        (10.749, 0.8, (1.53071, 55.69)),
        (5.4, d14, None),
        (10.027, 1.31, (1.53071, 55.69)),  # 15
        (35.824, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-5")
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
