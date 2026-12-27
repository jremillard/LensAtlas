"""US8023814B2/example-5: zoom lens, 18 elements, 14.473 to 135.434 mm, f/4.07 to 6.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d32, d34
    1: (14.4729, 4.07421, 41.5356, 0.66, 4.559, 19.6493, 9.4585, 2.800756),
    2: (44.3138, 5.46288, None, 22.7257, 3.6343, 9.2648, 27.47, 2.830524),
    3: (135.4335, 6.09784, None, 42.6368, 6.655, 2.5625, 40.9988, 2.858647),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-15.2252, 2.52697e-05, -5.64467e-08, -7.35157e-10, 6.02872e-12, -1.20876e-14),
    13: (0.0, -1.18627e-04, 3.31215e-06, -4.98682e-08, 3.82451e-10, -1.56034e-12),
    14: (-246.76, -5.33359e-05, 2.4275e-06, -4.25379e-08, 3.50327e-10, -9.42154e-13),
    16: (0.0, -1.88639e-05, -1.6863e-07, -2.47382e-09, 8.88812e-12, -1.49176e-12),
    17: (0.0, 2.44994e-05, -3.99045e-07, 6.20417e-09, -1.58881e-10, -1.9309e-13),
    22: (0.0, -1.60567e-06, 2.26576e-07, -7.00856e-09, 7.69602e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d32, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (99.1398, 2.3347, (1.84666, 23.8)),  # 1
        (52.3711, 6.3202, (1.497, 81.6)),
        (-925.2164, 0.15, None),
        (50.9, 6.0486, (1.7003, 47.8)),
        (202.8916, d5, None),  # 5
        (152.6508, 0.1, (1.51358, 51.6)),
        (100.8446, 1.1, (1.898, 34)),
        (13.1286, 6.1122, None),
        (-20.1363, 0.8027, (1.883, 40.8)),
        (-48.4305, 0.8126, None),  # 10
        (31.2734, 2.9854, (1.94595, 18)),
        (-72.1065, d12, None),
        (-22.7416, 1.2113, (1.69385, 53.1)),
        (82.0106, d14, None),
        (INF, 0.7847, None),  # 15: stop
        (23.9329, 2.5107, (1.692, 50.6)),
        (-43.2855, 2.3297, None),
        (16.5499, 3.1742, (1.713, 53.9)),
        (-158.787, 0.8093, (2.00069, 25.5)),
        (15.4985, 1.5988, None),  # 20
        (34.8231, 6.0154, (1.59201, 67)),
        (-18.7757, 0.8013, None),
        (102.3945, 2.8626, (1.80486, 24.7)),
        (-13.3588, 0.8122, (1.83481, 42.7)),
        (16.7909, 2.7727, None),  # 25
        (25.4358, 4.0213, (1.497, 81.6)),
        (-13.9753, 0.8, (1.8377, 42)),
        (-49.244, 1.1746, None),
        (-15.1776, 0.8, (1.726, 53.4)),
        (-30.1564, 0.5407, None),  # 30
        (36.4046, 3.4347, (1.5168, 64.2)),
        (-61.9877, d32, None),
        (INF, 4.2, (1.5168, 64.2)),
        (INF, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023814B2/example-5")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
