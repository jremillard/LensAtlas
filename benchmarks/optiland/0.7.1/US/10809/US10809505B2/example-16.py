"""US10809505B2/example-16: zoom lens, 9 elements, 3.43 to 12.01 mm, f/3.19 to 5.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d16
    1: (3.43, 3.19, 65.195, 25.67, 2.4, 3.8, 1.11),
    2: (6.42, 3.95, None, 9.55, 5.2, 4.96, 1.86),
    3: (12.01, 5.48, None, 1.5, 12.18, 6.43, 0.8),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -3.72931e-05, 1.89572e-07),
    4: (-1.566, 0.0, 0.0),
    5: (0.0, 1.46434e-04, -1.20274e-06),
    6: (0.0, 7.19595e-05, -1.04935e-06),
    8: (0.0, -3.72e-05, 5.60586e-08),
    9: (0.0, 1.42419e-04, 1.69752e-06),
    13: (0.0, -1.31085e-03, 2.14798e-05),
    14: (0.0, -1.21073e-03, 1.32961e-05),
    15: (0.0, 8.70903e-04, -1.54606e-05),
    16: (0.0, 1.33279e-03, -1.88046e-05),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (160.355, 1.4, (1.72916, 54.68)),  # 1
        (10.0, 5.72, None),
        (-53.459, 1.6, (1.53071, 55.69)),
        (9.207, 3.28, None),
        (44.236, 2.65, (1.63493, 23.89)),  # 5
        (-41.893, d6, None),
        (INF, 0.5, None),  # 7: stop
        (9.684, 5.62, (1.8061, 40.92)),
        (45.95, 0.72, None),
        (17.157, 0.85, (1.84666, 23.78)),  # 10
        (5.901, 2.06, (1.497, 81.61)),
        (-24.526, d12, None),
        (12.586, 0.85, (1.53071, 55.69)),
        (6.865, d14, None),
        (114.926, 2.1, (1.53071, 55.69)),  # 15
        (-10.821, d16, None),
        (60.571, 1.01, (1.53071, 55.69)),
        (-141.171, 0.8, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-16")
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
