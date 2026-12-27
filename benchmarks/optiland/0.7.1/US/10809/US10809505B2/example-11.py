"""US10809505B2/example-11: zoom lens, 8 elements, 3.75 to 11.25 mm, f/2.86 to 4.4. Optiland 0.7.1.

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
    1: (3.75, 2.86, 55.8, 25.85, 2.4, 3.8),
    2: (6.5, 3.48, None, 12.73, 3.46, 5.24),
    3: (11.25, 4.4, None, 4.33, 5.66, 6.3),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0, 4.01494e-06, 6.73338e-06),
    9: (0.0, 8.60759e-04, 1.07426e-05),
    13: (0.0, 4.17582e-04, -1.79774e-05),
    14: (0.0, 6.37043e-04, 4.44571e-06),
    15: (0.0, -1.19565e-03, 5.07009e-05),
    16: (0.0, -4.2756e-05, 3.1771e-05),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (22.749, 1.2, (1.883, 40.76)),  # 1
        (9.39, 6.66, None),
        (-118.406, 1.0, (1.72916, 54.68)),
        (11.522, 2.0, None),
        (12.335, 3.0, (1.92286, 18.9)),  # 5
        (18.475, d6, None),
        (INF, 0.5, None),  # 7: stop
        (7.32, 2.79, (1.7432, 49.34)),
        (-102.916, 0.55, None),
        (78.483, 0.8, (1.90366, 31.32)),  # 10
        (6.581, 2.17, (1.497, 81.61)),
        (-7.702, d12, None),
        (224.796, 0.8, (1.53071, 55.69)),
        (5.4, d14, None),
        (-19.781, 2.12, (1.53071, 55.69)),  # 15
        (-6.359, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-11")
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
