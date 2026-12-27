"""US10185131B2/example-9: zoom lens, 9 elements, 14.19 to 40.84 mm, f/3.63 to 5.77. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (14.19, 3.63, 41.6, 21.85, 9.18, 1.74),
    2: (24.14, 4.61, None, 8.76, 9.82, 6.7),
    3: (40.84, 5.77, None, 2.0, 9.46, 16.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.6551e-06, 1.89251e-07, -1.82841e-10, 0.0),
    4: (0.0, 1.46909e-05, 2.29144e-07, 0.0, 0.0),
    7: (0.0, -3.79449e-05, -7.96296e-08, 0.0, 0.0),
    8: (0.0, 8.31258e-05, 1.97382e-07, 0.0, 0.0),
    13: (0.0, 6.79418e-05, 4.59739e-06, -2.48651e-07, 1.16932e-08),
    17: (0.0, -3.91665e-06, 1.16045e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (65.557, 0.9, (1.94595, 17.98)),  # 1
        (16.718, 5.06, None),
        (-88.24, 0.9, (1.8061, 40.92)),
        (23.101, 0.65, None),
        (19.838, 4.28, (1.94595, 17.98)),  # 5
        (418.035, d6, None),
        (9.538, 3.67, (1.497, 81.61)),
        (-309.161, 0.5, None),
        (140.536, 1.8, (1.497, 81.61)),
        (-22.276, 0.9, (2.00069, 25.46)),  # 10
        (-36.252, 1.0, None),
        (INF, 2.88, None),  # 12: stop
        (-637.823, 3.85, (1.58313, 59.38)),
        (-5.509, 0.92, (1.8061, 40.92)),
        (-21.738, d15, None),  # 15
        (-8.2, 1.82, (1.497, 81.61)),
        (-29.073, d17, None),
        (INF, 2.6, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-9")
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
