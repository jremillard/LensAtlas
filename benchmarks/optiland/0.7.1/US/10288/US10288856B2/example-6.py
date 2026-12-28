"""US10288856B2/example-6: zoom lens, 22 elements, 4.85 to 174.58 mm, f/1.76 to 3.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d10, d18, d26, d31
    1: (4.85, 1.76, 33.36, 0.6, 59.56, 16.71, 4.52),
    2: (28.43, 3.22, 6.215, 37.2, 18.71, 8.68, 16.79),
    3: (174.58, 3.9, 1.025, 54.82, 1.95, 19.93, 4.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 4.91439e-05, -2.33489e-07, -1.93507e-10),
    20: (0.0, -2.01479e-05, 4.07274e-08, 0.0),
    21: (0.0, 3.67763e-05, 3.98627e-08, 0.0),
}  # fmt: skip


def rows(d10, d18, d26, d31):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (761.763, 1.46, (1.755, 52.32)),  # 1
        (72.038, 10.97, (1.43875, 94.93)),
        (-215.403, 0.1, None),
        (142.899, 1.0, (1.64, 60.08)),
        (55.732, 9.9, (1.43875, 94.93)),  # 5
        (1313.534, 0.37, None),
        (59.296, 7.56, (1.43875, 94.93)),
        (-678.534, 0.1, None),
        (48.781, 5.53, (1.43875, 94.93)),
        (160.099, d10, None),  # 10
        (57.257, 1.0, (1.76802, 49.24)),
        (7.632, 5.45, None),
        (-11.8, 0.52, (1.497, 81.54)),
        (13.743, 3.0, (1.801, 34.97)),
        (-212.524, 1.7, None),  # 15
        (-13.906, 0.5, (1.43875, 94.93)),
        (-96.565, 3.22, (1.64, 60.08)),
        (-21.289, d18, None),
        (INF, 1.2, None),  # 19: stop
        (19.635, 5.0, (1.497, 81.54)),  # 20
        (-36.958, 0.2, None),
        (1489.642, 0.7, (1.6516, 58.55)),
        (19.461, 5.3, (1.43875, 94.93)),
        (-23.588, 1.54, None),
        (-97.248, 0.6, (1.64, 60.08)),  # 25
        (32.827, d26, None),
        (24.918, 3.2, (1.43875, 94.93)),
        (-26.336, 0.5, None),
        (25.009, 3.2, (1.43875, 94.93)),
        (-21.7, 0.6, (1.72916, 54.68)),  # 30
        (55.0, d31, None),
        (56.731, 0.6, (1.72916, 54.68)),
        (7.785, 3.0, (1.51633, 64.14)),
        (-79.881, 2.61, None),
        (16.0, 0.8, (1.6779, 55.34)),  # 35
        (7.84, 2.5, (1.43875, 94.93)),
        (-63.424, 2.14, None),
        (INF, 2.12, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10288856B2/example-6")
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
