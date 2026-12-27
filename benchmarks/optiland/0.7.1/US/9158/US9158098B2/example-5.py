"""US9158098B2/example-5: zoom lens, 12 elements, 4.55 to 174.88 mm, f/3.88 to 6.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d20, d22, d24
    1: (4.55, 3.88, 43.05, 0.41, 16.73, 0.8, 3.13, 9.05),
    2: (28.21, 5.0, None, 19.39, 6.27, 13.4, 4.51, 4.54),
    3: (174.88, 6.88, None, 28.29, 0.5, 6.83, 29.6, 1.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 4.85772e-04, -1.06983e-06, -4.38703e-07, 9.23372e-09),
    12: (0.0, 1.96415e-04, -1.07949e-05, 0.0, 0.0),
    16: (0.0, -3.22634e-04, -2.20402e-06, -1.74689e-08, -5.39377e-09),
    17: (0.0, 2.4492e-04, 0.0, 0.0, 0.0),
    23: (0.0, -2.72542e-04, -1.6619e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d20, d22, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (81.806, 1.0, (1.91082, 35.25)),  # 1
        (36.191, 0.1, None),
        (37.061, 3.19, (1.497, 81.54)),
        (-498.419, 0.1, None),
        (35.0, 2.91, (1.456, 90.28)),  # 5
        (290.553, 0.1, None),
        (27.7, 3.0, (1.456, 90.28)),
        (114.422, d8, None),
        (-71.57, 0.4, (1.883, 40.76)),
        (7.63, 1.98, None),  # 10
        (-10.161, 0.45, (1.74156, 49.21)),
        (11.909, 0.69, None),
        (17.463, 1.5, (1.94595, 17.98)),
        (-43.852, d14, None),
        (INF, 0.66, None),  # 15: stop
        (6.138, 2.46, (1.58313, 59.46)),
        (-96.248, 0.77, None),
        (20.534, 0.8, (1.91082, 35.25)),
        (4.64, 2.77, (1.48749, 70.23)),
        (-14.09, d20, None),  # 20
        (-105.171, 0.62, (1.51633, 64.14)),
        (15.733, d22, None),
        (66.048, 1.55, (1.4971, 81.56)),
        (-11.578, d24, None),
        (INF, 1.0, (1.51633, 64.14)),  # 25
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9158098B2/example-5")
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
