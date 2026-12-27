"""US9134517B2/example-12: zoom lens, 12 elements, 12.37 to 98.97 mm, f/3.61 to 5.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d21
    1: (12.37, 3.61, 46.275, 0.5, 27.98, 3.85, 6.99),
    2: (35.58, 5.33, None, 14.98, 9.75, 7.53, 18.01),
    3: (98.97, 5.83, None, 36.91, 0.5, 10.8, 19.62),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-1.026, 1.82483e-05, 4.12514e-07, -4.4749e-10),
    15: (0.0, 1.19324e-04, 6.23383e-08, -1.85963e-09),
    22: (0.0, -4.12741e-05, 1.17815e-07, 0.0),
    23: (0.0, -4.15253e-05, 5.36222e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (65.234, 1.4, (1.84666, 23.78)),  # 1
        (40.0, 5.38, (1.497, 81.61)),
        (142.112, 0.15, None),
        (42.739, 3.61, (1.816, 46.62)),
        (120.0, d5, None),  # 5
        (81.029, 0.7, (1.83481, 42.71)),
        (11.149, 6.88, None),
        (-40.379, 0.7, (1.883, 40.76)),
        (41.92, 0.4, None),
        (25.071, 3.64, (1.84666, 23.78)),  # 10
        (-77.219, 2.03, None),
        (-31.741, 0.7, (1.497, 81.61)),
        (-187.786, d13, None),
        (12.23, 3.38, (1.58313, 59.38)),
        (-28.618, 1.0, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (390.9, 0.7, (1.883, 40.8)),
        (9.9, 3.9, (1.497, 81.61)),
        (-13.461, d19, None),
        (-58.613, 0.7, (1.59551, 39.24)),  # 20
        (14.0, d21, None),
        (-164.63, 4.0, (1.52542, 55.78)),
        (-21.689, 12.74, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9134517B2/example-12")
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
