"""US8218238B2/embodiment-1: zoom lens, 17 elements, 4.23 to 6.1 mm, f/1.66 to 1.72. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d27, d32
    1: (4.23, 1.66, 35.62, 0.84, 48.68, 12.83, 6.0),
    2: (23.78, 2.34, 7.26, 35.36, 14.16, 9.04, 9.79),
    3: (84.45, 2.88, 2.05, 46.86, 2.66, 12.78, 6.05),
    4: (7.87, 1.81, 21.05, 16.95, 32.57, 11.31, 7.52),
    5: (45.71, 2.65, 3.79, 42.26, 7.26, 9.32, 9.51),
    6: (6.1, 1.72, 26.42, 10.97, 38.55, 11.94, 6.89),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (-10.9914, 0.0, 5.66094e-05, 0.0, -1.61718e-08, 0.0, 1.63644e-09, 0.0, -1.40944e-11, 0.0, 2.00841e-13),
    23: (1.7153, 1.28672e-05, 0.0, -2.15384e-06, 0.0, -9.29422e-09, 0.0, 4.82488e-11, 0.0, -1.03291e-12, 0.0),
    24: (-5.23637, -3.2151e-06, 0.0, -4.20683e-06, 0.0, 2.2599e-08, 0.0, -2.52983e-10, 0.0, 0.0, 0.0),
    28: (-0.212081, 0.0, 1.86431e-05, 0.0, -2.32517e-07, 0.0, 1.73499e-09, 0.0, 1.90953e-11, 0.0, 0.0),
    29: (-4.84583, 0.0, 3.10197e-05, 0.0, -2.3098e-07, 0.0, 2.05564e-09, 0.0, 1.83243e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d27, d32):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (277.697, 3.2, (1.84666, 23.9)),  # 1
        (78.417, 1.77, None),
        (102.26, 7.87, (1.59319, 67.9)),
        (-473.342, 0.2, None),
        (59.147, 8.61, (1.497, 81.5)),  # 5
        (469.988, 0.2, None),
        (54.259, 4.55, (1.83481, 42.7)),
        (112.224, d8, None),
        (64.116, 1.15, (2.00069, 25.5)),
        (11.037, 3.85, None),  # 10
        (137.955, 1.0, (1.864, 40.6)),
        (30.493, 2.64, None),
        (-26.474, 0.85, (1.7725, 49.6)),
        (39.705, 0.9, None),
        (30.932, 3.1, (1.94595, 18)),  # 15
        (-56.563, d16, None),
        (INF, 2.73, None),  # 17: stop
        (80.052, 0.8, (1.883, 40.8)),
        (15.992, 4.2, (1.84666, 23.9)),
        (-25.691, 0.17, None),  # 20
        (-22.044, 0.8, (2.0033, 28.3)),
        (65.582, 4.75, None),
        (46.989, 3.0, (1.58313, 59.4)),
        (-28.227, 0.2, None),
        (-275.075, 0.8, (1.80518, 25.4)),  # 25
        (53.576, 1.5, (1.48749, 70.2)),
        (-254.23, d27, None),
        (29.675, 3.6, (1.58313, 59.4)),
        (-48.318, 0.2, None),
        (94.258, 0.9, (1.92286, 18.9)),  # 30
        (28.823, 3.5, (1.51633, 64.1)),
        (-38.371, d32, None),
        (INF, 0.8, (1.5242, 60)),
        (INF, 2.43, (1.544, 70)),
        (INF, 1.5, None),  # 35
        (INF, 20.0, (1.58913, 61.1)),
        (INF, 0.5, (1.49831, 65.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8218238B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
