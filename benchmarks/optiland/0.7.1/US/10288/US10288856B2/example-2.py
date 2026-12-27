"""US10288856B2/example-2: zoom lens, 21 elements, 4.82 to 144.54 mm, f/1.6 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d24, d29
    1: (4.82, 1.6, 34.855, 0.6, 66.37, 16.39, 2.99),
    2: (26.36, 2.99, None, 43.96, 23.02, 6.68, 12.69),
    3: (144.54, 3.3, None, 65.81, 1.16, 9.87, 9.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 6.42244e-05, -2.72946e-07, 5.7705e-10, 0.0),
    10: (0.0, 3.80243e-06, 0.0, 0.0, 0.0),
    18: (0.0, -7.57698e-06, -2.29413e-08, 3.73082e-10, -1.5555e-12),
    19: (0.0, 4.70246e-05, 2.21108e-08, 4.01297e-10, -1.0103e-12),
}  # fmt: skip


def rows(d8, d16, d24, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (317.592, 1.46, (1.755, 52.32)),  # 1
        (69.935, 12.23, (1.43875, 94.93)),
        (-219.017, 0.1, None),
        (81.779, 1.0, (1.64, 60.08)),
        (50.144, 8.22, (1.43875, 94.93)),  # 5
        (682.576, 0.1, None),
        (48.467, 7.26, (1.43875, 94.93)),
        (569.238, d8, None),
        (-79.376, 1.0, (1.76802, 49.24)),
        (10.133, 6.4, None),  # 10
        (-12.465, 0.5, (1.497, 81.54)),
        (45.631, 2.85, (1.801, 34.97)),
        (-27.254, 0.1, None),
        (-29156753.884, 0.5, (1.43875, 94.93)),
        (15.53, 2.38, (1.64, 60.08)),  # 15
        (46.24, d16, None),
        (INF, 1.2, None),  # 17: stop
        (17.709, 4.36, (1.497, 81.54)),
        (-154.026, 0.7, None),
        (-93.211, 0.7, (1.6516, 58.55)),  # 20
        (28.527, 5.3, (1.43875, 94.93)),
        (-20.759, 0.76, None),
        (56.517, 0.6, (1.64, 60.08)),
        (20.574, d24, None),
        (16.178, 4.21, (1.43875, 94.93)),  # 25
        (-30.092, 0.1, None),
        (18.854, 4.74, (1.43875, 94.93)),
        (-16.261, 0.5, (1.72916, 54.68)),
        (25.35, d29, None),
        (-34.158, 3.0, (1.72916, 54.68)),  # 30
        (-15.236, 3.0, (1.51633, 64.14)),
        (-62.457, 0.2, None),
        (12.845, 0.8, (1.6779, 55.34)),
        (5.297, 5.18, (1.43875, 94.93)),
        (273.688, 1.7, None),  # 35
        (INF, 2.12, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10288856B2/example-2")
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
