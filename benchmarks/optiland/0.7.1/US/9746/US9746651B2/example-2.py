"""US9746651B2/example-2: zoom lens, 18 elements, 1 to 35.998 mm, f/1.6 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d16, d19, d27, d29
    1: (1.0, 1.60055, 34.598, 0.108, 5.5669, 2.3532, 0.3389, 0.4925),
    2: (5.9997, 3.603, 6.5771, 3.7365, 1.9383, 0.8024, 1.3393, 1.043),
    3: (35.9983, 4.70479, 1.1156, 5.5587, 0.1162, 0.2325, 0.3091, 2.6431),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 5.50611e-02, -2.06976e-02, 4.42094e-03),
    12: (0.0, 6.23395e-02, -2.40079e-02, 7.24415e-03),
    17: (0.0, -3.9244e-03, -8.27527e-05, -2.36362e-05),
    21: (0.0, 1.48995e-02, -1.13438e-03, 1.40729e-04),
    26: (0.0, -1.00576e-02, -3.04374e-02, -8.77072e-03),
    27: (0.0, 4.42561e-03, -3.2199e-02, -1.17694e-03),
}  # fmt: skip


def rows(d8, d16, d19, d27, d29):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (15.5711, 0.3488, (1.80518, 25.5)),  # 1
        (9.0669, 0.0023, (1.56732, 42.8)),
        (9.0669, 1.4363, (1.437, 95.1)),
        (-86.472, 0.0465, None),
        (9.0345, 0.8961, (1.497, 81.6)),  # 5
        (43.7567, 0.0465, None),
        (6.5667, 0.8937, (1.59282, 68.6)),
        (17.008, d8, None),
        (10.1509, 0.1628, (2.001, 29.1)),
        (1.7995, 0.885, None),  # 10
        (-2.8157, 0.1395, (1.88202, 37.2)),
        (7.6219, 0.0233, None),
        (2.7026, 0.8383, (1.95906, 17.5)),
        (-3.255, 0.0023, (1.56732, 42.8)),
        (-3.255, 0.1163, (2.001, 29.1)),  # 15
        (5.1493, d16, None),
        (3.0784, 0.4756, (1.59201, 67)),
        (8.2061, 0.3687, None),
        (INF, d19, None),  # 19: stop
        (2.0354, 0.8372, (1.55332, 71.7)),  # 20
        (11.7932, 0.0465, None),
        (2.5086, 0.1244, (2.001, 29.1)),
        (1.3931, 0.0023, (1.56732, 42.8)),
        (1.3931, 0.9485, (1.497, 81.6)),
        (5.4121, 0.1356, None),  # 25
        (3.6681, 0.3379, (1.5176, 63.5)),
        (-17.6674, d27, None),
        (9.7575, 0.1163, (1.8042, 46.5)),
        (1.814, d29, None),
        (8.0822, 0.2943, (1.64769, 33.8)),  # 30
        (-6.5397, 0.2325, None),
        (INF, 0.3488, (1.5168, 64.2)),
        (INF, 0.9281, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9746651B2/example-2")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
