"""US10809505B2/example-3: zoom lens, 8 elements, 3.43 to 12 mm, f/2.03 to 3.43. Optiland 0.7.1.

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
    1: (3.43, 2.03, 65.51, 24.44, 2.4, 3.8),
    2: (6.42, 2.6, None, 10.56, 4.04, 6.65),
    3: (12.0, 3.43, None, 1.5, 11.28, 5.47),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.21078e-04, -1.49989e-06),
    4: (-1.505, 3.64113e-04, -4.31785e-06),
    5: (0.0, 1.44294e-04, -2.58598e-06),
    6: (0.0, 1.44117e-05, -1.92182e-06),
    8: (0.0, -7.74716e-05, -1.84248e-07),
    9: (0.0, 1.84935e-04, 1.05261e-07),
    13: (0.0, -5.44665e-04, 2.08158e-05),
    14: (0.0, -3.75204e-04, 1.15393e-05),
    15: (0.0, 1.32007e-03, 2.07288e-05),
    16: (0.0, 2.10795e-03, 4.52739e-05),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (106.833, 1.4, (1.72916, 54.68)),  # 1
        (10.0, 5.71, None),
        (-37.476, 1.6, (1.53071, 55.69)),
        (8.7, 2.55, None),
        (25.907, 2.74, (1.63493, 23.89)),  # 5
        (-77.885, d6, None),
        (INF, 0.5, None),  # 7: stop
        (7.666, 2.44, (1.854, 40.39)),
        (238.702, 0.98, None),
        (25.11, 0.85, (2.001, 29.13)),  # 10
        (4.842, 3.72, (1.497, 81.61)),
        (-13.399, d12, None),
        (459.996, 0.85, (1.53071, 55.69)),
        (13.913, d14, None),
        (12.918, 1.65, (1.53071, 55.69)),  # 15
        (-71.557, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-3")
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
