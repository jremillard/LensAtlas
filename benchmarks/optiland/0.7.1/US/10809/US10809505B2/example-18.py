"""US10809505B2/example-18: zoom lens, 9 elements, 3.53 to 12.36 mm, f/1.94 to 3.24. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16
    1: (3.53, 1.94, 69.73, 21.22, 4.03, 3.67),
    2: (6.6, 2.43, None, 8.65, 7.6, 4.3),
    3: (12.36, 3.24, None, 1.3, 15.35, 3.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.198, -1.49825e-04, -7.81709e-07, 8.64503e-10),
    11: (0.0, 1.84136e-04, -1.03936e-06, 2.53756e-08),
    15: (0.0, -6.88584e-04, 3.18227e-05, 0.0),
    16: (0.0, -1.24019e-03, 2.35653e-05, 0.0),
    17: (0.0, 4.80194e-04, -9.17362e-06, 0.0),
    18: (0.0, 1.73787e-03, -2.06705e-05, 0.0),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (62.752, 1.2, (1.816, 46.62)),  # 1
        (8.88, 6.33, None),
        (-99.283, 1.0, (1.6516, 58.55)),
        (13.186, 1.5, None),
        (14.337, 2.5, (1.89286, 20.36)),  # 5
        (43.032, 3.0, None),
        (-33.316, 0.9, (1.72916, 54.68)),
        (-896.864, d8, None),
        (INF, 0.5, None),  # 9: stop
        (9.243, 2.98, (1.7432, 49.34)),  # 10
        (-39.408, 0.92, None),
        (20.889, 0.8, (2.001, 29.13)),
        (6.495, 3.93, (1.43875, 94.66)),
        (-12.904, d14, None),
        (-21.247, 0.8, (1.53071, 55.69)),  # 15
        (8.282, d16, None),
        (8.85, 2.36, (1.53071, 55.69)),
        (-13.548, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-18")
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
