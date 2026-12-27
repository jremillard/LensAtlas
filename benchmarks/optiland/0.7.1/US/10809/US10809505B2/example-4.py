"""US10809505B2/example-4: zoom lens, 8 elements, 3.43 to 12.01 mm, f/2.02 to 3.32. Optiland 0.7.1.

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
    1: (3.43, 2.02, 67.645, 22.16, 2.4, 3.8),
    2: (6.42, 2.5, None, 9.1, 5.59, 4.42),
    3: (12.01, 3.32, None, 1.66, 12.89, 3.8),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0, -1.02723e-04, -9.19949e-08),
    9: (0.0, 2.76596e-04, -2.31887e-08),
    13: (0.0, -3.31698e-03, 9.95905e-05),
    14: (0.0, -4.38301e-03, 8.45256e-05),
    15: (0.0, 1.64846e-03, -2.56048e-05),
    16: (0.0, 2.87943e-03, -6.70306e-06),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (32.21, 1.2, (1.883, 40.76)),  # 1
        (9.749, 6.76, None),
        (-27.638, 1.0, (1.72916, 54.68)),
        (12.398, 2.0, None),
        (16.137, 3.0, (1.92286, 18.9)),  # 5
        (41.45, d6, None),
        (INF, 0.5, None),  # 7: stop
        (8.128, 3.56, (1.7432, 49.34)),
        (-69.1, 0.63, None),
        (32.311, 0.8, (1.90366, 31.32)),  # 10
        (5.463, 3.62, (1.497, 81.61)),
        (-12.006, d12, None),
        (10.924, 0.8, (1.53071, 55.69)),
        (5.518, d14, None),
        (9.201, 1.39, (1.53071, 55.69)),  # 15
        (39.826, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-4")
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
