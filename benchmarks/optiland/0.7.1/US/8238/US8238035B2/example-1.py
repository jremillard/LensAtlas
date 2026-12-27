"""US8238035B2/example-1: zoom lens, 15 elements, 14.29 to 147.28 mm, f/4.08 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d16, d21, d27
    1: (14.29, 4.08, 40.1, 0.5, 2.706, 12.772, 5.081, 6.424, 11.899),
    2: (45.79, 5.68, None, 21.229, 2.877, 5.692, 2.261, 2.394, 32.807),
    3: (147.28, 5.77, None, 46.316, 6.149, 1.402, 0.983, 1.175, 42.342),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (44.417, 4.2031e-05, -7.4052e-07, 7.3001e-09, -3.6364e-11, 7.0703e-14),
    8: (0.4167, 2.0472e-05, -8.4199e-07, 4.8452e-09, -1.7103e-11, 0.0),
    17: (0.0084, -2.0286e-05, 1.739e-07, -2.2692e-09, 1.9132e-11, 0.0),
    18: (-75.9294, -2.2343e-05, 4.5417e-07, -3.2814e-09, 1.727e-12, 2.0758e-13),
    22: (0.1523, -1.1838e-05, 4.4451e-07, 2.5858e-10, 2.7464e-11, 0.0),
    23: (-0.763, 6.4571e-05, 4.9448e-07, 6.726e-10, 4.8251e-11, 4.2985e-13),
}  # fmt: skip


def rows(d6, d12, d15, d16, d21, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (107.429, 2.1, (1.8, 29.84)),  # 1
        (51.934, 0.2, None),
        (51.586, 6.75, (1.497, 81.54)),
        (-350.456, 0.15, None),
        (45.821, 4.65, (1.618, 63.33)),  # 5
        (139.892, d6, None),
        (92.127, 1.2, (1.80476, 40.87)),
        (13.098, 5.1, None),
        (-27.15, 0.9, (1.7725, 49.6)),
        (168.754, 0.15, None),  # 10
        (25.991, 3.05, (1.80518, 25.42)),
        (-57.701, d12, None),
        (-16.073, 0.9, (1.788, 47.37)),
        (18.419, 2.7, (1.7552, 27.51)),
        (-94.698, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (20.03, 4.5, (1.58313, 59.38)),
        (-67.433, 0.15, None),
        (16.633, 3.4, (1.618, 63.33)),
        (-236.437, 0.9, (1.90366, 31.32)),  # 20
        (16.385, d21, None),
        (16.893, 8.499, (1.4965, 81.53)),
        (-21.997, 6.153, None),
        (-27.909, 1.9, (1.53172, 48.84)),
        (-16.073, 1.2, (1.883, 40.76)),  # 25
        (32.284, 3.0, (1.69895, 30.13)),
        (-48.781, d27, None),
        (INF, 4.082, (1.51633, 64.14)),
        (INF, 0.745, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8238035B2/example-1")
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
