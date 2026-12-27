"""US8081253B2/example-2: zoom lens, 7 elements, 5.08 to 19.71 mm, f/2.69 to 6.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (5.08, 2.69, 39.145, 12.17, 2.6, 3.43),
    2: (8.03, 3.49, None, 7.34, 6.63, 2.64),
    3: (19.71, 6.22, None, 1.3, 18.43, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.6521e-04, -1.84232e-05, 1.54796e-07, 0.0),
    2: (0.775, 6.83359e-04, -1.28637e-05, 2.06468e-07, -3.45662e-08),
    6: (-1.904, 1.02323e-03, 5.25597e-07, -4.66818e-06, -7.03594e-08),
    7: (0.0, 2.16799e-04, 2.80625e-05, -7.06696e-06, 0.0),
    11: (0.0, -1.21144e-03, 4.31564e-05, 0.0, 0.0),
    14: (-1.253, -7.50374e-04, 2.86564e-05, -3.30381e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-28.624, 0.8, (1.8061, 40.92)),  # 1
        (7.102, 1.51, None),
        (8.465, 1.25, (1.92286, 18.9)),
        (15.0, d4, None),
        (INF, 0.5, None),  # 5: stop
        (4.584, 1.68, (1.58313, 59.38)),
        (-15.102, 0.1, None),
        (6.386, 1.2, (1.8061, 40.92)),
        (22.01, 0.5, (1.80518, 25.42)),
        (3.04, d10, None),  # 10
        (-13.0, 0.8, (1.52542, 55.78)),
        (-12.693, 0.1, None),
        (-23.585, 2.02, (1.52542, 55.78)),
        (-6.191, d14, None),
        (INF, 0.5, (1.54771, 62.84)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8081253B2/example-2")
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
