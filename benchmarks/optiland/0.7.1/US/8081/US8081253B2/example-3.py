"""US8081253B2/example-3: zoom lens, 6 elements, 4.07 to 14.25 mm, f/2.96 to 6.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d13
    1: (4.07, 2.96, 43.91, 11.65, 2.3, 2.74),
    2: (6.43, 3.68, None, 6.36, 4.83, 2.85),
    3: (14.25, 6.17, None, 1.6, 13.74, 2.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.4862e-03, -3.26084e-05, -1.55682e-07, 7.46342e-09, 0.0, 0.0),
    2: (0.392, 1.5571e-03, 1.17426e-05, -2.92295e-07, -1.27276e-07, 0.0, 0.0),
    3: (0.0, 2.81277e-04, 2.02191e-07, 0.0, 2.1004e-08, 2.0141e-09, -1.39554e-10),
    6: (-2.195, 1.00603e-03, -1.08685e-04, 1.06757e-06, -1.49012e-06, 0.0, 0.0),
    7: (0.0, 1.64463e-04, -4.05406e-05, -1.34042e-05, 0.0, 0.0, 0.0),
    13: (-1.481, 1.97334e-04, -1.36749e-05, 1.20016e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-57.999, 0.8, (1.85135, 40.1)),  # 1
        (6.2, 2.5, None),
        (11.815, 1.19, (2.10225, 16.8)),
        (18.266, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.296, 2.27, (1.54969, 71.75)),
        (-9.05, 0.1, None),
        (5.495, 1.35, (1.92286, 20.88)),
        (2.856, d9, None),
        (-10.0, 0.8, (1.52542, 55.78)),  # 10
        (-11.124, 0.16, None),
        (-15.0, 1.68, (1.58313, 59.38)),
        (-5.592, d13, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8081253B2/example-3")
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
