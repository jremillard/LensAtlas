"""US8064144B2/table-27: zoom lens, 12 elements, 4.523 to 74.916 mm, f/2.67 to 4.21. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.5227, 2.67412, 40.134, 0.6545, 28.4185, 5.4751, 1.3091, 4.610724),
    2: (32.1468, 3.40666, 6.402, 25.5587, 2.2206, 7.2857, 9.9194, 2.392487),
    3: (74.9158, 4.20747, 2.7184, 32.3597, 1.3091, 20.7204, 0.7504, 4.302079),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-6.51516, 1.89183e-04, -2.49064e-06, 2.77094e-08, 6.84399e-10, -5.15964e-11),
    9: (19.6222, 1.45171e-04, -5.85108e-06, 1.29651e-07, -3.48894e-09, -1.54662e-11),
    16: (0.0, -3.5533e-04, -1.23807e-06, -8.99076e-07, 4.13198e-08, 0.0),
    19: (0.0, -1.5231e-05, 8.65343e-07, -6.40898e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (46.445, 1.3, (1.84666, 23.8)),  # 1
        (32.725, 6.0, (1.497, 81.6)),
        (-982.643, 0.15, None),
        (31.737, 3.2, (1.60311, 60.7)),
        (80.082, d5, None),  # 5
        (67.965, 0.7, (1.90366, 31.3)),
        (7.582, 4.7, None),
        (-19.909, 0.8, (1.66547, 55.2)),
        (30.643, 0.85, None),
        (20.439, 2.45, (1.92286, 20.9)),  # 10
        (-35.61, 0.6, (1.83481, 42.7)),
        (205.152, d12, None),
        (INF, 2.3, None),  # 13: stop
        (8.348, 1.9, (1.6968, 55.5)),
        (53.887, 2.25, None),  # 15
        (9.737, 1.58, (1.66547, 55.2)),
        (-19.974, 0.5, (1.71736, 29.5)),
        (6.457, d18, None),
        (13.572, 3.8, (1.60602, 57.4)),
        (-11.077, 0.6, (1.68893, 31.2)),  # 20
        (-48.338, d21, None),
        (INF, 1.5, (1.51633, 64)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8064144B2/table-27")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
