"""US10295806B2/embodiment-21: zoom lens, 19 elements, 18.54 to 55.5 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d10, d15, d22, d27, d31, d37
    1: (18.54, 4.12, 38.6, 46.61, 6.1, 20.91, 1.71, 2.77, 37.15),
    2: (30.01, 4.12, 26.25, 26.73, 14.06, 13.48, 5.14, 19.63, 36.2),
    3: (55.5, 4.12, 14.93, 6.85, 30.32, 2.69, 28.69, 9.32, 37.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (8.12321, 2.11802e-06, -8.90132e-10, 4.31892e-14),
    26: (0.294657, -1.70311e-06, 6.12641e-09, 5.47472e-12),
    27: (132.11, 5.96444e-06, 1.09325e-08, 2.22197e-11),
    32: (8.13086, -5.92042e-06, -4.4361e-09, -6.3921e-11),
    33: (2.84396, -3.92304e-06, -3.20331e-09, -5.56953e-11),
}  # fmt: skip


def rows(d10, d15, d22, d27, d31, d37):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (101.966, 2.6, (1.65844, 50.9)),  # 1
        (28.875, 13.02, None),
        (-70.075, 1.65, (1.8208, 42.7)),
        (65.465, 0.17, None),
        (63.828, 2.21, (1.92286, 18.9)),  # 5
        (112.038, 2.06, None),
        (109.686, 5.12, (1.48749, 70.2)),
        (-83.194, 0.17, None),
        (194.993, 1.51, (1.92286, 18.9)),
        (95.187, d10, None),  # 10
        (176.062, 1.13, (1.92286, 18.9)),
        (53.194, 3.51, (1.9165, 31.6)),
        (-147.006, 1.05, None),
        (45.073, 2.82, (1.757, 47.8)),
        (377.147, d15, None),  # 15
        (INF, 1.5, None),
        (-78.508, 0.77, (1.85025, 30.1)),
        (44.753, 2.61, None),
        (-65.341, 0.81, (1.51633, 64.1)),
        (55.798, 2.19, (1.95906, 17.5)),  # 20
        (-131.416, 2.32, None),
        (INF, d22, None),  # 22: stop
        (749.168, 0.86, (1.76182, 26.5)),
        (40.283, 3.2, (1.53775, 74.7)),
        (-76.383, 0.17, None),  # 25
        (31.815, 7.12, (1.4971, 81.6)),
        (-217.663, d27, None),
        (-59.592, 1.34, (1.43875, 94.9)),
        (-41.199, 0.48, None),
        (59.123, 1.21, (1.68893, 31.1)),  # 30
        (25.501, d31, None),
        (86.512, 7.35, (1.497, 81.5)),
        (-69.543, 0.74, None),
        (-48.004, 1.19, (1.9165, 31.6)),
        (-278.443, 1.97, None),  # 35
        (166.13, 3.59, (1.83481, 42.7)),
        (-65.316, d37, None),
        (INF, 2.39, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10295806B2/embodiment-21")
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
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
