"""US8081253B2/example-6: zoom lens, 6 elements, 4.61 to 16.14 mm, f/2.89 to 6.01. Optiland 0.7.1.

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
    1: (4.61, 2.89, 40.12, 12.71, 2.3, 3.09),
    2: (7.29, 3.6, None, 6.91, 4.94, 3.08),
    3: (16.14, 6.01, None, 1.6, 13.95, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.19304e-04, -1.59914e-05, -2.00653e-07, 7.26801e-09),
    2: (0.576, 4.20396e-04, 1.23717e-05, -1.88963e-06, -4.69727e-08),
    6: (-2.144, 8.73053e-04, -4.2815e-05, -1.50232e-05, -2.57889e-06),
    7: (0.0, -3.19558e-04, 5.83092e-05, -3.9748e-05, 0.0),
    13: (-6.15, -1.0491e-03, 4.05974e-05, -8.82329e-07, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-101.96, 0.8, (1.8061, 40.92)),  # 1
        (6.026, 2.24, None),
        (7.927, 1.25, (1.92286, 18.9)),
        (11.714, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.32, 1.61, (1.58313, 59.38)),
        (-11.28, 0.1, None),
        (5.926, 1.5, (1.92286, 18.9)),
        (2.876, d9, None),
        (-10.0, 0.8, (1.497, 81.61)),  # 10
        (-11.321, 0.1, None),
        (-44.614, 1.56, (1.497, 81.61)),
        (-7.436, d13, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8081253B2/example-6")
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
