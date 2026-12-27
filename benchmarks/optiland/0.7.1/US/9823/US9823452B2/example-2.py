"""US9823452B2/example-2: zoom lens, 8 elements, 14.28 to 41.16 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d6, d12, d16
    1: (14.28, 3.6, 41.05, 7.51, 9.32, 11.57, 1.11),
    2: (24.26, 4.5, None, 8.71, 3.6, 7.39, 14.19),
    3: (41.16, 5.8, None, 4.83, 1.0, 5.95, 29.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.14746e-05, -2.22199e-07, 7.61955e-10, -7.50212e-12, -5.57614e-14),
    7: (0.0, -4.44026e-05, -9.99398e-08, 0.0, 0.0, 0.0),
    8: (0.225, 7.5966e-05, -1.99448e-07, 0.0, 0.0, 0.0),
    15: (0.0, 2.11485e-04, -1.33603e-06, 2.02084e-09, 4.41446e-10, 0.0),
    16: (0.0, 9.66989e-05, -1.84982e-06, 5.04395e-09, 1.19975e-10, 0.0),
}  # fmt: skip


def rows(d4, d6, d12, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (72.804, 1.8, (1.80139, 45.45)),  # 1
        (12.967, 4.6, None),
        (19.0, 2.79, (1.92286, 20.88)),
        (31.48, d4, None),
        (-16.5, 1.2, (1.7725, 49.6)),  # 5
        (-40.249, d6, None),
        (13.595, 2.8, (1.72903, 54.04)),
        (-31.549, 1.3, None),
        (INF, 3.0, None),  # 9: stop
        (360.334, 1.0, (1.90366, 31.32)),  # 10
        (9.242, 3.49, (1.497, 81.54)),
        (-16.916, d12, None),
        (-41.552, 3.5, (1.84666, 23.78)),
        (-17.376, 2.73, None),
        (-9.558, 1.5, (1.58313, 59.46)),  # 15
        (-40.884, d16, None),
        (INF, 2.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9823452B2/example-2")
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
