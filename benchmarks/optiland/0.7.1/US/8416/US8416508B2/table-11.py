"""US8416508B2/table-11: zoom lens, 6 elements, 2.87 to 8.55 mm, f/3.5 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d13, d15, d19
    1: (2.87, 3.5, 48.0, 7.219, 0.84, 2.195, 0.001746),
    2: (5.1, 4.9, 27.7, 3.408, 4.843, 2.005, 0.002588),
    3: (8.55, 6.1, 16.8, 0.13, 2.125, 8.0, 0.009441),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -2.718e-03, -1.39e-05, -5.571e-06),
    5: (0.0, -5.773e-03, 1.733e-04, 0.0),
    8: (0.0, -3.416e-03, 2.289e-04, 0.0),
    10: (0.0, -3.141e-03, -2.935e-04, -2.615e-04),
    11: (0.0, 7.032e-03, -4.106e-03, 2.001e-04),
    12: (0.0, 6.2e-04, -5.829e-03, 3.015e-04),
    13: (0.0, 4.55e-04, -2.585e-03, 3.486e-04),
    14: (0.0, -5.996e-04, -1.856e-04, -3.835e-05),
    15: (0.0, -6.259e-04, -1.493e-04, -3.316e-05),
}  # fmt: skip


def rows(d8, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.5, (1.58913, 61.2)),  # 1
        (4.323, 1.113, None),
        (INF, 4.871, (1.744, 44.9)),
        (INF, 0.192, None),
        (-56.67, 0.5, (1.54358, 55.7)),  # 5
        (4.381, 0.125, None),
        (4.534, 1.178, (1.60641, 27.2)),
        (17.866, d8, None),
        (INF, 0.0, None),  # 9: stop
        (3.31, 2.241, (1.497, 81.6)),  # 10
        (-4.727, 0.428, None),
        (21.963, 0.629, (1.60641, 27.2)),
        (3.585, d13, None),
        (INF, 1.045, (1.54358, 55.7)),
        (-10.679, d15, None),  # 15
        (INF, 4.423, (1.744, 44.9)),
        (INF, 0.2, None),
        (INF, 0.445, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8416508B2/table-11")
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
