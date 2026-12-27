"""US9823452B2/example-11: zoom lens, 10 elements, 14.49 to 41.46 mm, f/3.63 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d8, d17, d19
    1: (14.49, 3.63, 39.995, 6.67, 6.97, 4.21, 1.93),
    2: (23.16, 4.6, None, 4.55, 4.28, 2.74, 9.09),
    3: (41.46, 5.78, None, 4.59, 1.5, 2.05, 22.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.23995e-04, 5.77691e-07, 1.5253e-09, 0.0),
    4: (0.0, -1.7502e-04, 6.47788e-07, 0.0, 0.0),
    7: (0.0, -4.21206e-05, 3.76411e-07, 0.0, 0.0),
    9: (0.0, -4.5521e-05, -2.56087e-07, 0.0, 0.0),
    10: (0.0, 7.87123e-05, 9.15992e-08, 0.0, 0.0),
    15: (0.0, -1.75655e-04, -4.87369e-06, 9.86936e-08, -1.22946e-09),
    19: (0.0, -1.08708e-04, -5.60085e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d8, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (-2726.891, 0.9, (1.90366, 31.32)),  # 1
        (15.819, 2.69, None),
        (27.627, 1.5, (1.63493, 23.89)),
        (22.941, 0.5, None),
        (19.277, 3.73, (1.92286, 18.9)),  # 5
        (87.882, d6, None),
        (-19.28, 0.9, (1.7432, 49.34)),
        (-184.609, d8, None),
        (10.299, 3.44, (1.55332, 71.68)),
        (-64.569, 0.5, None),  # 10
        (10.263, 2.87, (1.497, 81.61)),
        (-121.831, 1.85, (1.92286, 20.88)),
        (27.398, 2.0, None),
        (INF, 2.29, None),  # 14: stop
        (45.39, 4.17, (1.68893, 31.07)),  # 15
        (-5.5, 0.9, (1.883, 40.76)),
        (-34.045, d17, None),
        (-8.2, 0.9, (1.6935, 53.21)),
        (-23.053, d19, None),
        (INF, 2.6, (1.51633, 64.14)),  # 20
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9823452B2/example-11")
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
