"""US11448862B2/embodiment-3: zoom lens, 17 elements, 72.13 to 194.06 mm, f/2.89 to 2.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d17, d25, d27, d31
    1: (72.13, 2.89, 16.7, 1.5, 10.41, 9.57, 9.69, 13.8, 17.06, 15.86),
    2: (100.0, 2.89, 12.21, 26.97, 9.24, 12.46, 6.8, 10.49, 16.73, 20.68),
    3: (194.06, 2.91, 6.36, 59.94, 2.9, 18.11, 1.15, 1.21, 21.22, 31.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -1.09244e-06, 1.04634e-09, 2.02132e-13, 0.0, 0.0),
    30: (0.0, 1.0914e-05, 1.43304e-08, -2.5459e-11, 1.38882e-13, -1.1676e-16),
}  # fmt: skip


def rows(d5, d11, d14, d17, d25, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (99.618, 7.7, (1.497, 81.5)),  # 1
        (581.439, 0.2, None),
        (107.681, 2.4, (1.6134, 44.3)),
        (51.46, 12.7, (1.43875, 94.7)),
        (INF, d5, None),  # 5
        (INF, 3.67, None),
        (-617.95, 1.45, (1.59282, 68.6)),
        (66.515, 3.79, None),
        (-81.698, 1.3, (1.76385, 48.5)),
        (42.75, 4.4, (1.85478, 24.8)),  # 10
        (285.171, d11, None),
        (INF, 0.5, None),  # 12: stop
        (52.335, 7.05, (1.497, 81.5)),
        (-87.607, d14, None),
        (-34.35, 1.2, (1.5927, 35.3)),  # 15
        (51.821, 5.0, (1.72825, 28.5)),
        (-93.944, d17, None),
        (126.864, 1.35, (2.0509, 26.9)),
        (45.374, 6.25, (1.497, 81.5)),
        (-64.472, 0.15, None),  # 20
        (114.577, 5.8, (1.497, 81.5)),
        (-44.904, 1.35, (2.0509, 26.9)),
        (-77.708, 0.15, None),
        (61.735, 4.45, (1.90043, 37.4)),
        (-412.192, d25, None),  # 25
        (159.922, 1.2, (1.618, 63.4)),
        (27.965, d27, None),
        (-113.431, 3.2, (1.85478, 24.8)),
        (-46.333, 6.54, None),
        (-23.301, 1.9, (1.58313, 59.4)),  # 30
        (-70.381, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11448862B2/embodiment-3")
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
