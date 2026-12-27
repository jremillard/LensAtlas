"""US8000025B2/table-20: zoom lens, 12 elements, 4.301 to 47.407 mm, f/3.26 to 5.08. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3008, 3.26165, 42.5203, 0.3402, 15.2947, 3.8356, 3.9057, 0.882972),
    2: (13.8156, 4.24209, None, 8.9311, 5.026, 3.6957, 8.5543, 0.879779),
    3: (47.4068, 5.08129, None, 18.1547, 1.2415, 12.7992, 2.9404, 0.865418),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.126014, -1.78233e-03, -2.10674e-04, 6.69814e-05, -2.74048e-05, 5.39168e-06, -5.55222e-07, 2.30211e-08),
    20: (0.0, -7.75064e-04, 6.14125e-05, -8.73167e-06, 2.05005e-07, 1.29818e-08, -4.93909e-10, 6.87949e-13),
    21: (0.0, -9.03803e-04, 7.96172e-05, -1.34273e-05, 7.25544e-07, -1.80856e-08, 3.95732e-10, -6.69981e-12),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (31.609, 0.757, (1.92286, 20.9)),  # 1
        (22.129, 0.01, (1.56732, 42.8)),
        (22.129, 2.858, (1.497, 81.6)),
        (221.467, 0.144, None),
        (19.829, 2.179, (1.72916, 54.7)),  # 5
        (56.238, d6, None),
        (44.935, 0.401, (1.883, 40.8)),
        (5.19, 2.941, None),
        (-28.986, 0.399, (1.7859, 43.9)),
        (12.335, 0.475, None),  # 10
        (10.207, 1.343, (1.94595, 18)),
        (47.995, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.302, 1.773, (1.497, 81.6)),
        (6803.896, 1.159, None),  # 15
        (8.435, 1.397, (1.80359, 40.8)),
        (49.889, 0.01, (1.56732, 42.8)),
        (49.889, 0.398, (1.84666, 23.8)),
        (5.299, d19, None),
        (11.721, 1.58, (1.51835, 70.3)),  # 20
        (-1629.065, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8000025B2/table-20")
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
