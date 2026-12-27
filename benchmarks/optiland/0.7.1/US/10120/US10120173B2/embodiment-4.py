"""US10120173B2/embodiment-4: zoom lens, 18 elements, 8.76 to 127.38 mm, f/2.88 to 4.63. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d25, d28
    1: (8.76, 2.88, 40.4, 1.0, 35.19, 13.55, 2.34, 17.91),
    2: (51.43, 3.74, None, 24.38, 11.82, 0.7, 15.01, 18.09),
    3: (127.38, 4.63, None, 34.39, 1.8, 0.7, 14.68, 18.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (25418.9, 8.39651e-05, -2.31743e-06, 1.32338e-08),
    11: (10.8019, 2.59711e-05, -2.56179e-06, 1.40038e-08),
    17: (-0.267657, -1.11197e-05, -1.56889e-08, -4.86597e-11),
    18: (-53.4856, 7.30667e-06, -9.86003e-09, 1.16698e-12),
}  # fmt: skip


def rows(d7, d15, d16, d25, d28):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (127.848, 1.6, (1.9165, 31.6)),  # 1
        (44.188, 6.28, (1.43875, 94.9)),
        (-398.741, 0.17, None),
        (54.825, 3.29, (1.43875, 94.9)),
        (225.85, 0.17, None),  # 5
        (46.091, 3.91, (1.76385, 48.5)),
        (339.544, d7, None),
        (-440.844, 0.82, (1.83481, 42.7)),
        (11.543, 4.17, None),
        (1425.898, 0.62, (1.58313, 59.5)),  # 10
        (41.873, 3.41, None),
        (-14.168, 0.62, (1.437, 95.1)),
        (-165.224, 0.17, None),
        (104.12, 1.82, (1.92286, 18.9)),
        (-56.837, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (16.025, 4.18, (1.58313, 59.4)),
        (-93.303, 3.01, None),
        (91.91, 0.61, (1.834, 37.2)),
        (17.277, 1.16, None),  # 20
        (35.972, 2.6, (1.437, 95.1)),
        (-42.626, 0.5, None),
        (20.001, 0.6, (1.95375, 32.3)),
        (13.67, 3.94, (1.53775, 74.7)),
        (-69.764, d25, None),  # 25
        (-56.658, 1.19, (2.00069, 25.5)),
        (-22.673, 0.83, (1.6968, 55.5)),
        (21.417, d28, None),
        (179.722, 4.21, (1.497, 81.5)),
        (-18.637, 0.76, (2.00069, 25.5)),  # 30
        (-36.055, 0.17, None),
        (28.209, 4.39, (1.53775, 74.7)),
        (-51.301, 11.7, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.0, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10120173B2/embodiment-4")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
