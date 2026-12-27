"""US11221463B2/example-11: zoom lens, 13 elements, 8.16 to 24.63 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19
    1: (8.16, 4.08, 57.215, 25.5, 26.19, 1.0),
    2: (14.18, 4.08, None, 8.11, 13.88, 14.95),
    3: (24.63, 4.08, None, 0.3, 5.6, 37.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.70203e-05, -1.3383e-07, 2.49245e-10, -7.95655e-13),
    4: (-0.791, 3.20127e-05, 9.74838e-09, -1.47651e-09, 1.84576e-12),
    8: (0.0, -5.06749e-06, 8.63869e-08, 0.0, 0.0),
    9: (0.0, -1.4548e-07, 9.2358e-08, 0.0, 0.0),
    11: (0.0, -1.21921e-05, 2.46107e-08, -3.0332e-10, 0.0),
    12: (0.0, 1.96033e-05, -3.1954e-08, -3.28292e-10, 0.0),
    20: (0.0, 7.22172e-06, 2.58208e-08, 0.0, 0.0),
    21: (0.0, 1.66799e-05, -6.75995e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (87.04, 2.4, (1.7725, 49.6)),  # 1
        (17.951, 2.0, None),
        (19.797, 2.5, (1.7432, 49.34)),
        (10.828, 13.59, None),
        (-34.342, 1.8, (1.437, 95.1)),  # 5
        (36.679, 5.37, (1.90043, 37.37)),
        (-612.823, d7, None),
        (45.801, 3.61, (1.55332, 71.68)),
        (747.899, d9, None),
        (INF, 1.3, None),  # 10: stop
        (15.578, 6.42, (1.497, 81.54)),
        (-56.178, 2.26, None),
        (32.341, 1.84, (1.437, 95.1)),
        (307.297, 1.0, (1.816, 46.62)),
        (18.998, 1.0, None),  # 15
        (31.418, 4.78, (1.497, 81.61)),
        (-10.524, 0.9, (1.816, 46.62)),
        (19.769, 4.31, (1.54072, 47.23)),
        (-15.373, d19, None),
        (44.567, 4.8, (1.4971, 81.56)),  # 20
        (-42.028, 1.0, None),
        (-36.214, 1.5, (2.001, 29.13)),
        (-65.843, 15.66, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-11")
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
