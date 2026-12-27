"""US9588324B2/example-2: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d19, d23
    1: (12.4, 1.8, 45.33, 0.5, 5.85, 8.85, 6.16, 0.5),
    2: (21.04, 2.2, None, 7.82, 4.34, 4.39, 4.39, 7.52),
    3: (35.71, 2.42, None, 12.47, 3.5, 0.85, 2.15, 19.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.02369e-05, -2.18429e-08, 3.90403e-12),
    5: (0.0, 3.19622e-08, 6.95961e-08, 0.0),
    9: (0.0, 1.79252e-05, 5.52627e-08, 0.0),
    12: (0.0, -1.51621e-05, 4.21766e-08, -4.85331e-11),
    13: (0.0, 3.2475e-05, -3.63363e-08, 0.0),
    19: (0.0, 7.92854e-05, 8.94951e-08, 2.0129e-09),
    23: (0.0, -2.79752e-05, 2.03247e-09, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d19, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (40.461, 1.2, (1.92286, 20.88)),  # 1
        (34.871, 5.5, (1.72916, 54.68)),
        (212.024, d3, None),
        (125.211, 0.7, (1.85135, 40.1)),
        (12.98, 6.48, None),  # 5
        (-87.24, 0.7, (1.83481, 42.71)),
        (45.311, 2.54, (1.94595, 17.98)),
        (-68.155, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-33.17, d10, None),  # 10
        (INF, 1.2, None),  # 11: stop
        (20.025, 6.73, (1.7432, 49.34)),
        (-29.647, 0.5, None),
        (34.325, 5.64, (1.51633, 64.14)),
        (-16.45, 0.7, (1.84666, 23.78)),  # 15
        (109.609, 4.79, None),
        (71.118, 0.7, (1.85135, 40.1)),
        (22.294, 5.06, (1.58313, 59.38)),
        (-18.928, d19, None),
        (-24.408, 2.35, (1.94595, 17.98)),  # 20
        (-17.482, 3.31, None),
        (-16.0, 0.8, (1.85135, 40.1)),
        (-70.838, d23, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-2")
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
