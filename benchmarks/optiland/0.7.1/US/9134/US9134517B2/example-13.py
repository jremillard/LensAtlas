"""US9134517B2/example-13: zoom lens, 12 elements, 12.37 to 98.97 mm, f/3.66 to 5.88. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d21
    1: (12.37, 3.66, 46.28, 0.5, 27.9, 2.94, 6.77),
    2: (34.89, 5.36, None, 13.39, 9.41, 7.69, 17.04),
    3: (98.97, 5.88, None, 37.05, 0.5, 11.65, 17.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -3.79054e-06, -9.01129e-08, 0.0),
    11: (0.0, 1.12212e-05, -3.2038e-07, 0.0),
    12: (0.0, -4.60448e-06, -4.83434e-07, 0.0),
    13: (0.0, -6.22804e-05, -2.2273e-07, 0.0),
    14: (-0.96, 2.48978e-05, 3.24628e-07, -2.5167e-09),
    15: (0.0, 9.222e-05, -1.15938e-07, -3.13306e-09),
    22: (0.0, -3.48589e-05, 7.14848e-08, 0.0),
    23: (0.0, -3.97779e-05, 1.67389e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (65.0, 1.4, (1.84666, 23.78)),  # 1
        (40.408, 5.39, (1.497, 81.61)),
        (148.519, 0.15, None),
        (43.367, 3.64, (1.7725, 49.6)),
        (129.806, d5, None),  # 5
        (102.12, 0.7, (1.72916, 54.68)),
        (10.74, 6.87, None),
        (-53.754, 0.7, (1.52542, 55.78)),
        (30.828, 1.06, None),
        (62.171, 3.12, (1.63493, 23.9)),  # 10
        (-33.76, 1.24, None),
        (-20.508, 0.7, (1.52542, 55.78)),
        (-59.369, d13, None),
        (11.493, 3.48, (1.58313, 59.38)),
        (-36.204, 1.0, None),  # 15
        (INF, 1.68, None),  # 16: stop
        (53.701, 0.7, (1.883, 40.8)),
        (8.323, 3.82, (1.497, 81.61)),
        (-17.545, d19, None),
        (-100.992, 0.7, (1.66998, 39.27)),  # 20
        (15.797, d21, None),
        (333.25, 4.0, (1.52542, 55.78)),
        (-25.969, 13.84, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9134517B2/example-13")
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
