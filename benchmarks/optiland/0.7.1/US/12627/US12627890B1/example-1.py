"""US12627890B1/example-1: zoom lens, 20 elements, 28.84 to 67.9 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d18, d27, d29, d31
    1: (28.84, 2.07, 36.86, 0.8, 11.97, 15.06, 4.37, 4.5, 9.76, 2.04),
    2: (45.0, 2.07, 25.675, 12.6, 10.34, 4.51, 2.34, 6.11, 8.24, 10.38),
    3: (67.9, 2.07, 17.66, 27.76, 5.88, 1.5, 0.8, 4.5, 9.52, 17.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.5455e-07, 1.44682e-09, -1.24362e-12, 9.27047e-16),
    7: (0.0, -2.13418e-06, -4.01958e-09, 6.8986e-12, -2.55762e-14),
    14: (0.0, -2.68928e-06, -1.24089e-09, 8.43422e-13, -5.17466e-15),
    25: (0.0, -8.8453e-06, 2.21432e-09, -4.45419e-12, -2.84836e-15),
    26: (0.0, 2.24035e-06, -8.84559e-09, 9.95383e-12, -2.32598e-14),
    28: (0.0, -1.46831e-05, 2.09725e-08, -4.74439e-11, 5.8242e-14),
    29: (0.0, -1.39927e-05, 2.83271e-09, -6.94955e-11, 3.14767e-15),
    30: (0.0, 9.87629e-06, -4.29107e-09, -7.29974e-13, 3.0484e-15),
    36: (0.0, 3.41935e-06, -5.86703e-09, 3.09634e-12, -7.09616e-16),
}  # fmt: skip


def rows(d5, d10, d12, d18, d27, d29, d31):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (110.0, 2.1, (1.86966, 20)),  # 1
        (87.898, 6.46, (1.59282, 68.6)),
        (300.34, 0.25, None),
        (70.337, 6.7, (1.64, 60.1)),
        (224.088, d5, None),  # 5
        (133.72, 1.6, (1.76802, 49.2)),
        (22.022, 10.97, None),
        (-64.456, 1.3, (1.618, 63.4)),
        (32.736, 5.12, (2.00069, 25.5)),
        (367.223, d10, None),  # 10
        (-27.666, 1.2, (1.755, 52.3)),
        (-49.478, d12, None),
        (INF, 0.7, None),  # 13: stop
        (47.53, 4.89, (1.85135, 40.1)),
        (-307.7, 1.12, None),  # 15
        (60.0, 3.98, (1.437, 95.1)),
        (-643.351, 1.2, (1.7725, 49.6)),
        (300.0, d18, None),
        (58.21, 1.2, (2.001, 29.1)),
        (22.057, 7.16, (1.497, 81.6)),  # 20
        (119.281, 0.2, None),
        (44.193, 8.3, (1.437, 95.1)),
        (-39.068, 1.2, (1.8061, 33.3)),
        (241.358, 0.2, None),
        (50.323, 8.0, (1.85135, 40.1)),  # 25
        (-40.584, -2.5, None),
        (INF, d27, None),
        (46.269, 1.1, (1.85135, 40.1)),
        (21.479, d29, None),
        (68.461, 4.2, (1.61881, 63.9)),  # 30
        (5263.379, d31, None),
        (186.138, 6.94, (1.963, 24.1)),
        (-35.546, 1.5, (1.69895, 30.1)),
        (89.389, 7.0, None),
        (-30.787, 1.25, (1.72916, 54.7)),  # 35
        (-62.556, 14.01, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12627890B1/example-1")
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
