"""US9088724B2/example-8: zoom lens, 11 elements, 4.55 to 87.83 mm, f/3.07 to 6.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d18, d20, d22
    1: (4.55, 3.07, 40.91, 0.34, 21.76, 2.09, 1.5, 4.11),
    2: (19.86, 5.13, None, 12.88, 6.96, 4.47, 8.64, 2.6),
    3: (87.83, 6.72, None, 27.24, 0.1, 4.86, 13.84, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -9.99155e-06, 2.07988e-09, 0.0),
    4: (0.0, -5.70393e-07, 3.98849e-08, 0.0),
    7: (0.0, -4.46296e-05, 1.37943e-06, 0.0),
    8: (0.0, -1.23087e-04, 1.7402e-06, 0.0),
    12: (0.0, -2.91745e-04, -4.15026e-07, 3.9439e-09),
    13: (0.0, 4.23024e-04, 6.65256e-07, 3.11395e-08),
    22: (0.0, 3.90756e-04, -4.28271e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (24.128, 1.0, (1.90366, 31.32)),  # 1
        (18.091, 0.1, None),
        (16.314, 3.9, (1.497, 81.54)),
        (-103.977, d4, None),
        (-148.933, 0.5, (2.001, 29.13)),  # 5
        (6.961, 2.46, None),
        (-10.446, 0.5, (1.72903, 54.04)),
        (127.312, 0.14, None),
        (27.188, 1.99, (1.94595, 17.98)),
        (-24.426, d10, None),  # 10
        (INF, 0.66, None),  # 11: stop
        (6.246, 2.2, (1.58313, 59.38)),
        (-25.432, 0.32, None),
        (12.829, 1.64, (1.58913, 61.14)),
        (-68.791, 0.5, (1.91082, 35.25)),  # 15
        (4.508, 0.13, None),
        (4.806, 2.29, (1.51633, 64.14)),
        (-11.91, d18, None),
        (-43.457, 0.52, (1.5311, 55.91)),
        (5.682, d20, None),  # 20
        (106.839, 2.35, (1.5311, 55.91)),
        (-9.301, d22, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9088724B2/example-8")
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
