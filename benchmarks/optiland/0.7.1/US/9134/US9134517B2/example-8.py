"""US9134517B2/example-8: zoom lens, 13 elements, 14.72 to 100.99 mm, f/3.72 to 5.75. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d24
    1: (14.72, 3.72, 41.375, 0.5, 27.54, 3.5, 4.1),
    2: (38.56, 5.22, None, 12.55, 10.82, 7.06, 14.29),
    3: (100.99, 5.75, None, 33.02, 1.5, 9.67, 14.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.754, -1.41359e-05, -8.94723e-08, 1.52539e-09, 0.0),
    10: (0.0, -1.24592e-05, -6.29341e-08, 1.66805e-09, 0.0),
    16: (-1.072, 3.33779e-05, 3.2609e-07, 7.26265e-11, 0.0),
    17: (0.0, 8.03146e-05, 1.081676e-07, -8.234206e-10, -3.11297e-12),
    23: (0.0, -4.36405e-05, 7.30537e-08, 5.12113e-09, 0.0),
}  # fmt: skip


def rows(d6, d14, d20, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (70.0, 2.1, (1.80518, 25.42)),  # 1
        (44.18, 0.2, None),
        (45.003, 4.21, (1.497, 81.61)),
        (263.429, 0.15, None),
        (41.819, 3.84, (1.61881, 63.85)),  # 5
        (193.548, d6, None),
        (92.165, 0.9, (1.91082, 35.25)),
        (13.438, 5.06, None),
        (-30.582, 1.0, (1.85135, 40.1)),
        (193.611, 0.64, None),  # 10
        (39.445, 2.78, (1.94595, 17.98)),
        (-62.827, 1.39, None),
        (-22.308, 0.9, (1.883, 40.76)),
        (-50.34, d14, None),
        (INF, 1.0, None),  # 15: stop
        (12.757, 3.69, (1.58313, 59.38)),
        (-54.689, 2.63, None),
        (29.232, 0.9, (1.90366, 31.32)),
        (8.814, 4.31, (1.51823, 58.9)),
        (-19.86, d20, None),  # 20
        (52.043, 1.0, (1.6968, 55.53)),
        (14.546, 2.0, None),
        (-36.05, 1.0, (1.52542, 55.78)),
        (35.15, d24, None),
        (192.208, 4.65, (1.497, 81.61)),  # 25
        (-22.536, 12.84, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9134517B2/example-8")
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
