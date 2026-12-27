"""US9134517B2/example-5: zoom lens, 13 elements, 12.62 to 100.96 mm, f/4.13 to 7.27. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d24
    1: (12.62, 4.13, 45.645, 0.5, 25.37, 1.53, 4.32),
    2: (36.35, 6.02, None, 14.85, 9.45, 4.93, 13.91),
    3: (100.96, 7.27, None, 31.75, 0.5, 8.05, 17.29),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-1.285, 2.45565e-05, 1.02426e-07, -5.38572e-10),
    16: (0.0, 5.69837e-05, -7.80434e-08, -4.44652e-10),
    23: (0.0, -3.10105e-05, 1.69209e-07, 2.39462e-08),
}  # fmt: skip


def rows(d6, d14, d20, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (81.355, 2.1, (1.80518, 25.42)),  # 1
        (44.575, 0.2, None),
        (45.076, 5.31, (1.497, 81.61)),
        (698.216, 0.15, None),
        (40.534, 3.9, (1.72916, 54.68)),  # 5
        (145.355, d6, None),
        (193.795, 0.9, (1.883, 40.8)),
        (11.397, 5.66, None),
        (-34.539, 0.9, (1.883, 40.8)),
        (111.611, 0.82, None),  # 10
        (26.561, 2.93, (1.94595, 17.98)),
        (-218.721, 0.56, None),
        (-150.173, 0.9, (2.001, 29.14)),
        (93.211, d14, None),
        (13.485, 2.86, (1.58313, 59.38)),  # 15
        (-47.246, 2.0, None),
        (INF, 2.0, None),  # 17: stop
        (18.144, 0.9, (1.90366, 31.32)),
        (8.091, 3.37, (1.497, 81.61)),
        (-22.66, d20, None),  # 20
        (32.071, 0.9, (1.59522, 67.74)),
        (9.81, 2.39, None),
        (-17.577, 1.0, (1.52542, 55.78)),
        (-52.918, d24, None),
        (-386.955, 5.24, (1.497, 81.61)),  # 25
        (-19.17, 12.84, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9134517B2/example-5")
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
