"""US7643219B2/example-1: zoom lens, 9 elements, 5.04 to 48.3 mm, f/3.5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d9, d15, d17
    1: (5.04, 3.5, 42.975, 0.6, 15.1, 3.56, 6.015045),
    2: (7.97, 3.55, None, 0.19, 9.74, 8.51, 5.919443),
    3: (16.99, 5.16, None, 6.57, 6.17, 17.5, 4.620359),
    4: (35.01, 6.43, None, 14.04, 2.84, 24.97, 5.476992),
    5: (48.3, 6.0, None, 19.35, 1.44, 22.06, 4.882327),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.49085e-04, 2.48124e-05, -5.03579e-07, 3.54445e-09),
    6: (0.0, -1.31642e-04, 1.82019e-05, 6.59813e-07, 7.20635e-09),
    9: (0.0, -3.59447e-04, 3.22167e-06, -3.61826e-07, -5.40868e-10),
    11: (0.0, -4.78685e-04, 9.56255e-07, -1.07325e-06, -6.93724e-08),
    12: (0.0, 3.11129e-04, -4.51312e-06, -1.17499e-06, -3.41016e-08),
    17: (0.0, 4e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (21.641, 0.8, (1.92286, 18.9)),  # 1
        (16.511, 0.71, None),
        (17.37, 2.5, (1.7725, 49.6)),
        (112.371, d4, None),
        (-79.898, 0.8, (1.883, 40.76)),  # 5
        (7.108, 2.17, None),
        (84.762, 1.96, (1.94595, 17.98)),
        (-15.078, 0.7, (1.883, 40.76)),
        (97.091, d9, None),
        (INF, 0.3, None),  # 10: stop
        (6.103, 2.21, (1.58313, 59.38)),
        (-20.0, 0.1, None),
        (5.254, 1.45, (1.7725, 49.6)),
        (11.559, 0.45, (2.00068, 25.47)),
        (3.571, d15, None),  # 15
        (242.641, 2.32, (1.7433, 49.33)),
        (-12.988, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7643219B2/example-1")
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
