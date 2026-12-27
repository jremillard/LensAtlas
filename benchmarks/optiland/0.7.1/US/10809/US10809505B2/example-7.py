"""US10809505B2/example-7: zoom lens, 8 elements, 3.43 to 12 mm, f/2.51 to 4.22. Optiland 0.7.1.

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
    1: (3.43, 2.51, 67.16, 23.24, 2.52, 3.95),
    2: (6.42, 3.09, None, 8.98, 6.65, 3.69),
    3: (12.0, 4.22, None, 1.5, 13.91, 3.8),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -2.76663e-05, -2.34322e-07),
    4: (-2.241, 6.93114e-05, 3.90561e-07),
    5: (0.0, -1.43731e-04, -5.92569e-07),
    6: (0.0, -1.71791e-04, -1.00157e-06),
    8: (0.0, -4.00937e-05, 5.29683e-07),
    9: (0.0, 3.15199e-04, 1.759e-06),
    13: (0.0, 2.4926e-03, -5.04733e-05),
    14: (0.0, 3.91856e-03, 5.55756e-06),
    15: (0.0, 2.18143e-03, -4.7844e-05),
    16: (0.0, 2.96696e-03, -7.94123e-05),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (89.498, 1.4, (1.72916, 54.68)),  # 1
        (10.0, 6.04, None),
        (-28.721, 1.6, (1.53071, 55.69)),
        (8.7, 2.79, None),
        (31.921, 2.45, (1.63493, 23.89)),  # 5
        (-69.187, d6, None),
        (INF, 0.5, None),  # 7: stop
        (7.489, 3.04, (1.854, 40.39)),
        (24.742, 0.87, None),
        (15.833, 0.85, (2.001, 29.13)),  # 10
        (5.017, 2.95, (1.497, 81.61)),
        (-12.873, d12, None),
        (7.997, 0.85, (1.63493, 23.89)),
        (5.4, d14, None),
        (-15.529, 2.58, (1.53071, 55.69)),  # 15
        (-6.005, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-7")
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
