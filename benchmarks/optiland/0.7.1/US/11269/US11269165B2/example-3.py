"""US11269165B2/example-3: zoom lens, 12 elements, 24.72 to 101.85 mm, f/4.29 to 7.31. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d2, d8, d17, d19, d21, d23
    1: (24.72, 4.29, 41.8, 0.7, 24.8, 2.5, 19.13, 0.8, 13.48),
    2: (67.42, 6.16, None, 21.58, 3.76, 7.72, 13.91, 6.53, 31.0),
    3: (101.85, 7.31, None, 33.94, 0.8, 7.68, 13.95, 20.03, 35.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, 3.30656e-05, -2.69644e-07, 4.13244e-09, -2.06529e-10, 1.91719e-12),
    20: (0.0, -4.65816e-05, 5.61223e-08, 3.33907e-09, -3.00761e-11, 5.7751e-14),
    21: (0.0, -4.90223e-05, 1.69299e-07, 8.90412e-10, -1.11111e-11, 2.20477e-14),
}  # fmt: skip


def rows(d2, d8, d17, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (60.794, 5.12, (1.60311, 60.6)),  # 1
        (540.251, d2, None),
        (94.023, 1.15, (1.90366, 31.3)),
        (15.577, 8.2, None),
        (-44.302, 0.9, (1.48749, 70.2)),  # 5
        (38.054, 1.23, None),
        (29.65, 2.91, (1.92286, 20.9)),
        (90.077, d8, None),
        (19.857, 2.71, (1.80518, 25.4)),
        (1806.956, 2.4, None),  # 10
        (16.245, 3.73, (1.59522, 67.7)),
        (-34.957, 0.7, (2.00069, 25.5)),
        (14.396, 3.41, None),
        (INF, 1.0, None),  # 14: stop
        (14.31, 0.7, (1.83481, 42.7)),  # 15
        (8.746, 5.79, (1.58313, 59.4)),
        (-28.898, d17, None),
        (297.133, 0.6, (1.56384, 60.7)),
        (19.207, d19, None),
        (-58.341, 1.8, (1.5311, 55.9)),  # 20
        (INF, d21, None),
        (111.997, 3.77, (1.84666, 23.8)),
        (-140.972, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11269165B2/example-3")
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
