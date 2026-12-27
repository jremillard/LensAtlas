"""US10185131B2/example-1: zoom lens, 7 elements, 14.79 to 42.52 mm, f/3.5 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (14.79, 3.5, 40.725, 15.39, 5.55, 3.25),
    2: (24.93, 4.6, None, 5.67, 4.28, 10.34),
    3: (42.52, 5.5, None, 0.7, 1.67, 25.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -5.74668e-05, -2.85515e-07, 0.0),
    6: (0.225, 9.81038e-05, -9.17744e-08, 0.0),
    11: (0.0, 5.10472e-06, 1.06606e-06, 0.0),
    13: (0.0, 6.39301e-06, 7.09436e-07, 0.0),
    14: (0.0, -3.88771e-05, 1.00042e-06, -4.58923e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-551.041, 0.8, (1.80139, 45.45)),  # 1
        (13.15, 3.5, None),
        (15.705, 2.59, (1.63493, 23.9)),
        (33.11, d4, None),
        (11.433, 3.74, (1.7432, 49.34)),  # 5
        (-35.917, 1.0, None),
        (INF, 1.0, None),  # 7: stop
        (-47.718, 0.8, (1.90366, 31.32)),
        (8.733, 4.0, (1.497, 81.61)),
        (-11.341, d10, None),  # 10
        (-37.072, 3.3, (1.63493, 23.9)),
        (-13.586, 2.5, None),
        (-8.492, 1.0, (1.53071, 55.69)),
        (67.596, d14, None),
        (INF, 3.0, (1.51633, 64.14)),  # 15
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-1")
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
