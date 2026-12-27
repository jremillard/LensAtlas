"""US9158098B2/example-7: zoom lens, 13 elements, 4.55 to 174.87 mm, f/3.88 to 6.83. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d8, d14, d20, d22, d26
    1: (4.55, 3.88, 42.7, 0.46, 17.18, 1.83, 3.22, 7.56),
    2: (28.21, 5.0, None, 20.16, 6.25, 15.23, 3.64, 3.75),
    3: (174.87, 6.83, None, 29.59, 0.5, 10.36, 26.19, 1.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 4.75888e-04, -4.84163e-06, -4.61247e-08, 1.91567e-09),
    10: (0.0, 3.05511e-04, 7.96439e-06, -4.67707e-07, 3.18936e-08),
    16: (0.0, -3.40099e-04, -1.19695e-06, -1.11057e-07, 1.97228e-09),
    17: (0.0, 2.42137e-04, -1.18219e-06, 4.72774e-08, 1.98463e-09),
    20: (0.0, -1.02403e-04, -3.30056e-06, -2.57322e-08, -1.85061e-08),
    22: (0.0, -2.29882e-05, 3.20844e-06, -2.47246e-08, 1.22198e-08),
    23: (0.0, 1.43207e-04, -1.90161e-05, 1.31754e-06, -2.63736e-08),
    24: (0.0, 3.75312e-04, -3.36777e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d20, d22, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (77.37, 1.0, (1.91082, 35.25)),  # 1
        (37.006, 0.13, None),
        (38.955, 3.0, (1.497, 81.54)),
        (-2000.0, 0.1, None),
        (34.434, 3.03, (1.43875, 94.93)),  # 5
        (343.788, 0.1, None),
        (28.937, 2.97, (1.43875, 94.93)),
        (125.948, d8, None),
        (-29.34, 0.4, (1.864, 40.58)),
        (7.822, 2.1, None),  # 10
        (-9.841, 0.45, (1.72916, 54.68)),
        (18.193, 0.54, None),
        (20.934, 1.45, (1.94595, 17.98)),
        (-38.153, d14, None),
        (INF, 0.5, None),  # 15: stop
        (6.678, 2.62, (1.58313, 59.46)),
        (-28.041, 0.79, None),
        (28.952, 0.8, (1.91082, 35.25)),
        (4.989, 2.86, (1.48749, 70.23)),
        (-14.515, d20, None),  # 20
        (486.61, 0.58, (1.497, 81.54)),
        (12.431, d22, None),
        (20.359, 1.71, (1.4971, 81.56)),
        (-13.318, 0.12, None),
        (-21.3, 0.36, (1.8044, 39.59)),  # 25
        (-27.293, d26, None),
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9158098B2/example-7")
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
