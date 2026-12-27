"""US9588324B2/example-15: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d3, d8, d12, d20, d24
    1: (12.4, 1.8, 45.89, 0.5, 4.19, 8.74, 6.42, 0.5),
    2: (21.04, 2.2, None, 8.92, 3.95, 4.28, 4.16, 7.62),
    3: (35.71, 2.42, None, 12.72, 3.5, 0.85, 1.12, 20.72),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.82413e-06, -3.1804e-09, -2.89705e-11),
    5: (0.0, -3.38058e-06, 7.71621e-09, 0.0),
    11: (0.0, 2.94045e-05, 1.2939e-07, 0.0),
    14: (0.0, -1.09203e-05, 3.27818e-08, 2.32571e-12),
    15: (0.0, 3.25035e-05, -3.94221e-08, 0.0),
    19: (0.0, -1.88641e-05, -2.39225e-07, 0.0),
    20: (0.0, 1.01467e-04, -1.50773e-07, 3.16271e-09),
    24: (0.0, -3.20227e-05, 8.74368e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d12, d20, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (40.392, 1.2, (1.92286, 20.88)),  # 1
        (28.702, 6.51, (1.72916, 54.68)),
        (241.745, d3, None),
        (96.396, 0.7, (1.85135, 40.1)),
        (11.676, 4.42, None),  # 5
        (41.677, 0.7, (1.85135, 40.1)),
        (15.694, 2.45, (1.94595, 17.98)),
        (36.533, d8, None),
        (-68.807, 1.39, (1.92286, 20.88)),
        (-28.545, 0.94, None),  # 10
        (-16.0, 0.7, (1.85135, 40.1)),
        (-49.642, d12, None),
        (INF, 1.2, None),  # 13: stop
        (18.434, 6.67, (1.7432, 49.34)),
        (-39.884, 1.65, None),  # 15
        (27.347, 5.8, (1.61772, 49.81)),
        (-15.853, 0.7, (1.92286, 20.88)),
        (54.043, 2.48, None),
        (139.35, 4.5, (1.53071, 55.69)),
        (-18.042, d20, None),  # 20
        (-42.071, 3.39, (1.92286, 20.88)),
        (-20.169, 2.9, None),
        (-16.69, 0.8, (1.85135, 40.1)),
        (-319.86, d24, None),
        (INF, 4.0, (1.51633, 64.14)),  # 25
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-15")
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
