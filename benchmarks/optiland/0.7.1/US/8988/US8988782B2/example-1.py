"""US8988782B2/example-1: zoom lens, 8 elements, 3.69 to 17.48 mm, f/2.6 to 6.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.6, 41.81, 16.65, 1.16, 1.75, 3.58),
    2: (10.5, 4.14, 20.25, 3.12, 7.31, 3.07, 3.93),
    3: (17.48, 6.06, 12.5, 1.0, 8.99, 10.01, 3.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-266164000.0, -1.38925e-04, 2.20083e-06, -2.71709e-08, 1.29429e-10),
    2: (-1.62092, 8.27763e-04, -1.18601e-05, 2.09054e-07, -3.07898e-09),
    6: (-0.231028, -2.08573e-04, -1.2249e-05, 1.34271e-06, -2.61622e-07),
    7: (41206.9, 4.93781e-04, -4.1515e-06, -1.66184e-06, 5.90758e-08),
    15: (0.181266, -1.34082e-05, -4.339e-06, -8.67249e-08, 2.39791e-08),
    17: (-2.35402, 2.14005e-04, -9.57932e-06, 2.40838e-07, -7.781e-10),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-7342.774, 0.7, (1.85135, 40.1)),  # 1
        (4.701, 2.38, None),
        (9.817, 1.61, (2.00272, 19.3)),
        (20.577, d4, None),
        (INF, -0.3, None),  # 5
        (6.018, 1.33, (1.83441, 37.3)),
        (-535.355, 0.2, None),
        (8.036, 0.98, (1.48749, 70.2)),
        (22.798, 0.4, (1.92286, 20.9)),
        (4.649, 1.01, None),  # 10
        (-47.756, 1.13, (1.497, 81.6)),
        (-6.296, 0.5, None),
        (INF, d13, None),  # 13: stop
        (18.641, 0.7, (1.55332, 71.7)),
        (9.415, d15, None),  # 15
        (33.595, 1.58, (1.6935, 53.2)),
        (-17.415, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8988782B2/example-1")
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
