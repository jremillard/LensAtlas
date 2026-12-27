"""US8081253B2/example-5: zoom lens, 6 elements, 4.75 to 16.61 mm, f/2.89 to 5.99. Optiland 0.7.1.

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
    1: (4.75, 2.89, 39.49, 13.33, 2.3, 3.23),
    2: (7.5, 3.66, None, 7.67, 5.62, 2.65),
    3: (16.61, 5.99, None, 1.6, 14.12, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.312, -9.90285e-05, -3.85629e-06, 7.70198e-08, -3.18495e-09),
    6: (-1.917, 7.66948e-04, -1.21977e-04, -1.62327e-05, -6.92312e-06),
    7: (0.0, -9.09506e-04, -1.35015e-05, -6.43215e-05, 0.0),
    13: (-3.163, -6.05348e-04, 7.34462e-06, -1.16607e-07, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (363.766, 0.75, (1.8061, 40.92)),  # 1
        (6.0, 2.04, None),
        (8.428, 1.28, (1.92286, 18.9)),
        (13.0, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.091, 1.54, (1.58313, 59.38)),
        (-13.846, 0.1, None),
        (5.213, 1.34, (1.92286, 18.9)),
        (2.64, d9, None),
        (-9.034, 0.8, (1.52542, 55.78)),  # 10
        (-11.0, 0.1, None),
        (-28.356, 1.69, (1.52542, 55.78)),
        (-6.084, d13, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8081253B2/example-5")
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
