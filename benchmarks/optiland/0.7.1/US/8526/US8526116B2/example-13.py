"""US8526116B2/example-13: zoom lens, 13 elements, 5.05 to 48.53 mm, f/3.91 to 6.97. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d8, d14, d15, d21, d24
    1: (5.05, 3.91, 38.77, 0.37, 13.63, 10.75, 3.83, 1.54),
    2: (14.0, 6.47, None, 6.23, 7.76, 5.15, 5.69, 5.29),
    3: (48.53, 6.97, None, 13.48, 0.51, 0.48, 9.49, 6.17),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -7.58837e-05, 5.45123e-07),
    6: (0.0, -1.45073e-04, 1.10767e-06),
    7: (0.0, 1.0682e-04, 2.03182e-07),
    8: (0.0, 2.21363e-04, -1.17891e-06),
    9: (0.0, -2.96088e-07, -3.87783e-06),
    10: (0.0, 3.13895e-05, -2.04445e-06),
    16: (0.0, -1.04239e-04, 1.5984e-09),
    17: (0.0, 1.44491e-04, -1.3916e-06),
    25: (0.0, 2.62391e-04, 6.7703e-06),
    26: (0.0, 3.63658e-04, 6.11788e-06),
}  # fmt: skip


def rows(d8, d14, d15, d21, d24):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (-137.977, 0.5, (1.91082, 35.25)),  # 1
        (18.296, 1.47, None),
        (INF, 13.0, (2.001, 29.14)),
        (INF, 0.2, None),
        (27.83, 2.42, (1.4971, 81.56)),  # 5
        (-21.781, 0.2, None),
        (17.646, 1.6, (1.55332, 71.68)),
        (5385.641, d8, None),
        (-81.876, 0.41, (1.85135, 40.1)),
        (8.178, 1.62, None),  # 10
        (-8.966, 0.43, (1.59282, 68.63)),
        (60.035, 0.2, None),
        (22.584, 1.56, (1.92286, 20.88)),
        (-38.516, d14, None),
        (INF, d15, None),  # 15: stop
        (6.5, 2.97, (1.58313, 59.38)),
        (-35.016, 0.2, None),
        (9.201, 2.44, (1.59551, 39.24)),
        (-6.978, 0.4, (1.91082, 35.25)),
        (4.312, 1.86, (1.497, 81.54)),  # 20
        (-14.893, d21, None),
        (21.967, 1.45, (1.69895, 30.13)),
        (-5.828, 0.43, (1.883, 40.76)),
        (5.997, d24, None),
        (23.736, 2.41, (1.4971, 81.56)),  # 25
        (-9.274, 2.37, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526116B2/example-13")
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
