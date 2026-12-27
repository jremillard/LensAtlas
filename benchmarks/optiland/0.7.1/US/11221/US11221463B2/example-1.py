"""US11221463B2/example-1: zoom lens, 13 elements, 8.16 to 24.5 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19
    1: (8.16, 4.08, 57.285, 26.79, 25.95, 1.0),
    2: (14.14, 4.08, None, 9.05, 15.6, 15.12),
    3: (24.5, 4.08, None, 2.0, 5.8, 36.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.60952e-05, -5.33431e-08, -9.2187e-11, 0.0),
    4: (-0.721, 1.53147e-05, 8.82411e-08, -1.45622e-09, 1.91847e-12),
    8: (0.0, 1.9555e-06, 2.23755e-07, 0.0, 0.0),
    9: (0.0, 1.17203e-05, 2.46583e-07, 0.0, 0.0),
    16: (0.0, -5.12474e-05, -3.39368e-08, -5.78608e-11, 0.0),
    20: (0.0, 1.6543e-05, -7.13193e-08, 0.0, 0.0),
    21: (0.0, 3.54655e-05, -1.23803e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (133.324, 2.4, (1.7725, 49.6)),  # 1
        (21.5, 2.0, None),
        (21.782, 2.5, (1.7432, 49.34)),
        (10.845, 13.11, None),
        (-168.644, 1.8, (1.437, 95.1)),  # 5
        (22.385, 5.92, (1.90043, 37.37)),
        (58.041, d7, None),
        (32.39, 3.7, (1.497, 81.54)),
        (190.525, d9, None),
        (INF, 1.3, None),  # 10: stop
        (16.64, 4.28, (1.55032, 75.5)),
        (-178.311, 0.94, None),
        (21.892, 3.66, (1.437, 95.1)),
        (-38.206, 1.0, (1.755, 52.32)),
        (20.718, 1.5, None),  # 15
        (39.654, 3.75, (1.497, 81.61)),
        (-14.487, 0.9, (1.816, 46.62)),
        (18.375, 3.5, (1.53172, 48.84)),
        (-16.268, d19, None),
        (83.001, 5.22, (1.4971, 81.56)),  # 20
        (-24.439, 1.0, None),
        (-24.608, 0.8, (2.001, 29.13)),
        (-38.147, 15.98, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-1")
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
