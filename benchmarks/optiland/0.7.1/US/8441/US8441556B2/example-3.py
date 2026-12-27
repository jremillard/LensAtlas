"""US8441556B2/example-3: zoom lens, 11 elements, 4.53 to 33.38 mm, f/3.84 to 6.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d22
    1: (4.53, 3.84, 44.66, 0.25, 25.53, 2.11, 6.8, 1.75),
    2: (15.58, 5.1, None, 7.72, 6.25, 8.98, 4.24, 2.75),
    3: (69.68, 6.19, None, 24.19, 0.84, 6.28, 7.98, 8.92),
    4: (10.05, 4.58, None, 3.24, 9.77, 6.27, 4.5, 3.13),
    5: (33.38, 6.34, None, 15.85, 3.23, 7.27, 4.48, 11.48),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.04975e-04, -1.18954e-06, -1.41468e-08),
    9: (0.0, 4.56315e-05, -1.82991e-06, 0.0),
    13: (0.0, -2.16467e-04, -1.72551e-06, 2.97517e-07),
    14: (0.0, 3.53153e-04, -3.59428e-06, 5.96921e-07),
    21: (0.0, -3.39071e-04, 1.03358e-06, -6.59153e-08),
    22: (0.0, -5.61e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (30.238, 0.7, (1.902, 25.1)),  # 1
        (22.363, 2.5, (1.497, 81.54)),
        (192.012, 0.1, None),
        (26.001, 1.75, (1.61272, 58.72)),
        (78.421, d5, None),  # 5
        (67.426, 0.3, (1.883, 40.76)),
        (5.953, 3.7, None),
        (-11.983, 0.4, (1.864, 40.58)),
        (54.032, 0.07, None),
        (20.608, 1.79, (1.92286, 18.9)),  # 10
        (-37.075, d11, None),
        (INF, -0.1, None),  # 12: stop
        (7.044, 3.03, (1.58313, 59.38)),
        (-34.597, 1.12, None),
        (18.735, 0.4, (1.90366, 31.32)),  # 15
        (5.134, 2.46, (1.51633, 64.14)),
        (-15.611, 0.0, None),
        (INF, d18, None),
        (35.82, 1.14, (1.58913, 61.14)),
        (6.6, d20, None),  # 20
        (11.037, 1.75, (1.5311, 55.91)),
        (99.216, d22, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8441556B2/example-3")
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
