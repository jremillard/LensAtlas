"""US10288856B2/example-4: zoom lens, 21 elements, 4.85 to 163.61 mm, f/1.8 to 4.06. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d17, d25, d30
    1: (4.85, 1.8, 33.41, 0.6, 58.83, 20.9, 6.16),
    2: (28.42, 3.02, 6.155, 39.71, 19.72, 8.43, 18.64),
    3: (163.61, 4.06, 1.085, 56.99, 2.45, 16.99, 10.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 5.50266e-05, -3.22177e-07, 1.92464e-10),
    19: (0.0, -1.35679e-05, 8.98349e-08, 0.0),
    20: (0.0, 4.54909e-05, 9.90974e-08, 0.0),
}  # fmt: skip


def rows(d10, d17, d25, d30):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (-412.287, 1.46, (1.6968, 55.53)),  # 1
        (96.578, 11.13, (1.43875, 94.93)),
        (-118.104, 0.1, None),
        (216.765, 1.0, (1.72916, 54.68)),
        (66.024, 10.0, (1.43875, 94.93)),  # 5
        (-279.727, 2.24, None),
        (59.267, 6.81, (1.43875, 94.93)),
        (-79322.928, 0.1, None),
        (46.636, 5.24, (1.43875, 94.93)),
        (111.302, d10, None),  # 10
        (178.922, 1.0, (1.72903, 54.04)),
        (7.911, 5.25, None),
        (-11.247, 0.52, (1.43875, 94.93)),
        (22.453, 0.2, None),
        (18.603, 3.0, (1.801, 34.97)),  # 15
        (-47.413, 0.5, (1.43875, 94.93)),
        (69.982, d17, None),
        (INF, 1.2, None),  # 18: stop
        (19.166, 5.0, (1.497, 81.54)),
        (-49.492, 0.2, None),  # 20
        (166.418, 0.7, (1.64, 60.08)),
        (19.364, 5.3, (1.43875, 94.93)),
        (-22.7, 0.2, None),
        (-239.609, 0.6, (1.64, 60.08)),
        (26.204, d25, None),  # 25
        (30.806, 2.8, (1.43875, 94.93)),
        (-60.03, 0.93, None),
        (34.012, 4.2, (1.43875, 94.93)),
        (-56.931, 0.6, (1.85478, 24.8)),
        (-190.812, d30, None),  # 30
        (26.599, 0.7, (1.64, 60.08)),
        (6.124, 2.8, (1.497, 81.54)),
        (38.579, 0.2, None),
        (16.596, 1.81, (1.64, 60.08)),
        (5.7, 3.5, (1.43875, 94.93)),  # 35
        (-28.707, 1.65, None),
        (INF, 2.12, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10288856B2/example-4")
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
