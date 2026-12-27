"""US10185131B2/example-10: zoom lens, 9 elements, 14.23 to 40.81 mm, f/3.63 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (14.23, 3.63, 41.495, 20.56, 8.92, 2.0),
    2: (24.17, 4.6, None, 8.4, 9.46, 7.0),
    3: (40.81, 5.78, None, 2.0, 9.11, 17.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.59276e-05, 1.99652e-07, -8.25523e-11, 0.0),
    4: (0.0, 4.04778e-07, 2.43332e-07, 0.0, 0.0),
    7: (0.0, -2.55059e-05, 8.52278e-08, 0.0, 0.0),
    8: (0.0, 9.22418e-05, 8.19004e-07, 0.0, 0.0),
    13: (0.0, -1.18119e-05, 2.82565e-06, -2.01219e-07, 9.46323e-09),
    17: (0.0, -3.6629e-06, 2.52548e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (88.057, 0.9, (1.94595, 17.98)),  # 1
        (18.425, 5.03, None),
        (-91.203, 0.9, (1.8061, 40.92)),
        (23.802, 0.73, None),
        (21.263, 4.36, (1.94595, 17.98)),  # 5
        (453.435, d6, None),
        (9.075, 4.0, (1.497, 81.61)),
        (30.835, 0.5, None),
        (17.493, 2.81, (1.497, 81.61)),
        (-39.971, 1.5, (2.00069, 25.46)),  # 10
        (-110.808, 2.21, None),
        (INF, 1.11, None),  # 12: stop
        (202.05, 2.57, (1.58313, 59.38)),
        (-5.693, 0.9, (1.8061, 40.92)),
        (-28.174, d15, None),  # 15
        (-8.2, 0.9, (1.497, 81.61)),
        (-27.873, d17, None),
        (INF, 2.6, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-10")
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
