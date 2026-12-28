"""US10288856B2/example-3: zoom lens, 21 elements, 4.85 to 147.13 mm, f/1.78 to 4.09. Optiland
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
    1: (4.85, 1.78, 33.51, 0.6, 58.57, 20.91, 6.02),
    2: (28.43, 3.01, 6.155, 39.69, 19.48, 8.59, 18.34),
    3: (147.13, 4.09, 1.205, 56.35, 2.82, 13.19, 13.74),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 4.62498e-05, -2.53865e-07, 2.41119e-10),
    19: (0.0, -1.53343e-05, 8.35335e-08, 0.0),
    20: (0.0, 4.45034e-05, 9.69499e-08, 0.0),
}  # fmt: skip


def rows(d10, d17, d25, d30):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (-409.623, 1.46, (1.6968, 55.53)),  # 1
        (94.731, 11.53, (1.43875, 94.93)),
        (-118.168, 0.1, None),
        (231.902, 1.0, (1.72916, 54.68)),
        (67.028, 10.0, (1.43875, 94.93)),  # 5
        (-258.268, 1.95, None),
        (59.126, 6.91, (1.43875, 94.93)),
        (-2459.069, 0.1, None),
        (46.889, 5.24, (1.43875, 94.93)),
        (106.984, d10, None),  # 10
        (241.092, 1.0, (1.72903, 54.04)),
        (8.321, 5.25, None),
        (-12.183, 0.52, (1.43875, 94.93)),
        (15.095, 3.0, (1.801, 34.97)),
        (-68.951, 0.58, None),  # 15
        (-28.253, 0.5, (1.43875, 94.93)),
        (-442.19, d17, None),
        (INF, 1.2, None),  # 18: stop
        (18.785, 5.0, (1.497, 81.54)),
        (-51.419, 0.2, None),  # 20
        (225.849, 0.7, (1.64, 60.08)),
        (19.679, 5.3, (1.43875, 94.93)),
        (-22.623, 0.2, None),
        (-503.333, 0.6, (1.64, 60.08)),
        (25.661, d25, None),  # 25
        (31.363, 2.8, (1.43875, 94.93)),
        (-56.351, 0.53, None),
        (27.965, 4.2, (1.43875, 94.93)),
        (-95.094, 0.6, (1.85478, 24.8)),
        (560.167, d30, None),  # 30
        (38.513, 0.7, (1.64, 60.08)),
        (6.312, 2.8, (1.497, 81.54)),
        (66.295, 0.2, None),
        (16.138, 1.81, (1.64, 60.08)),
        (5.7, 3.5, (1.43875, 94.93)),  # 35
        (-27.696, 1.88, None),
        (INF, 2.12, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10288856B2/example-3")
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
