"""US10185131B2/example-3: zoom lens, 8 elements, 14.53 to 41.56 mm, f/3.67 to 5.74. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d16
    1: (14.53, 3.67, 41.19, 18.64, 4.97, 3.74),
    2: (24.63, 4.29, None, 6.09, 5.32, 9.25),
    3: (41.56, 5.74, None, 0.7, 2.51, 24.53),
}

ASPHERES = {  # surface: K, A4, A6
    7: (0.0, -5.01016e-05, -6.21902e-08),
    8: (0.225, 8.77419e-05, 7.86763e-08),
    15: (0.0, -1.34322e-05, 2.52661e-07),
    16: (0.0, 2.4654e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (75.995, 0.9, (1.83481, 42.71)),  # 1
        (12.696, 4.1, None),
        (-42.06, 0.8, (1.72916, 54.68)),
        (-95.241, 0.3, None),
        (20.768, 2.18, (1.84666, 23.78)),  # 5
        (47.496, d6, None),
        (10.82, 3.46, (1.7432, 49.34)),
        (-57.21, 1.0, None),
        (INF, 1.0, None),  # 9: stop
        (-139.774, 0.8, (1.90366, 31.32)),  # 10
        (7.933, 3.72, (1.497, 81.61)),
        (-13.585, d12, None),
        (-18.82, 2.34, (1.63493, 23.9)),
        (-10.81, 2.5, None),
        (-8.315, 1.0, (1.53071, 55.69)),  # 15
        (-147.917, d16, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 2.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-3")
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
