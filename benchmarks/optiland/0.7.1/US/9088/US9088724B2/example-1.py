"""US9088724B2/example-1: zoom lens, 12 elements, 4.56 to 87.45 mm, f/2.98 to 6.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d11, d19, d21, d23
    1: (4.56, 2.98, 40.73, 0.35, 18.31, 1.9, 3.73, 3.3),
    2: (20.88, 4.93, None, 10.81, 5.88, 4.21, 9.58, 2.48),
    3: (87.45, 6.97, None, 20.4, 0.1, 4.13, 15.96, 0.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.8543e-06, 3.27528e-08, 2.01131e-10),
    4: (0.0, 9.58006e-06, 5.17154e-08, 0.0),
    7: (-108.071, -7.36982e-05, 4.29192e-06, -4.87693e-08),
    13: (0.0, -5.33289e-04, -7.06333e-06, -3.68233e-07),
    14: (0.0, 3.43038e-04, -3.34905e-06, 1.28017e-07),
    23: (0.0, 6.81915e-04, -9.11597e-06, 4.96046e-08),
}  # fmt: skip


def rows(d4, d11, d19, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (28.316, 0.7, (1.92286, 20.88)),  # 1
        (20.781, 0.1, None),
        (17.99, 2.8, (1.59282, 68.63)),
        (-72.292, d4, None),
        (-63.768, 0.4, (2.001, 29.13)),  # 5
        (9.706, 1.75, None),
        (-40.569, 0.4, (1.72903, 54.04)),
        (10.06, 2.15, (1.94595, 17.98)),
        (-64.282, 0.6, None),
        (-14.698, 0.4, (1.883, 40.8)),  # 10
        (-52.918, d11, None),
        (INF, 0.2, None),  # 12: stop
        (5.427, 1.6, (1.59201, 67.02)),
        (-41.053, 0.38, None),
        (7.909, 0.81, (1.6516, 58.55)),  # 15
        (9.194, 0.32, (2.00069, 25.46)),
        (4.577, 0.4, None),
        (8.245, 1.2, (1.6968, 55.53)),
        (-55.924, d19, None),
        (100.386, 0.38, (1.6516, 58.55)),  # 20
        (5.404, d21, None),
        (89.154, 1.92, (1.6935, 53.21)),
        (-9.106, d23, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9088724B2/example-1")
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
