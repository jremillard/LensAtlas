"""US8199411B2/example-2: zoom lens, 16 elements, 17.5 to 38.79 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d21, d28
    1: (17.5, 4.1, 52.0, 22.34, 1.0, 14.5, 38.451123),
    2: (24.0, 4.1, None, 11.38, 5.47, 10.03, 45.424217),
    3: (38.79, 4.1, None, 1.04, 12.5, 3.0, 63.388842),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (108.078, 0.0, 1.027e-05, 0.0, -1.82e-08, 0.0, 2.717e-11, 0.0, -2.444e-14, 0.0, 1.301e-17),
    2: (-0.117, -5.384e-05, 5.585e-06, -1.386e-06, 5.799e-08, 4.592e-10, -1.131e-10, 0.0, 0.0, 0.0, 0.0),
    3: (184.041, 0.0, -1.324e-05, 0.0, 2.165e-08, 0.0, -6.754e-11, 0.0, -8.208e-16, 0.0, 0.0),
    28: (0.072, 2.375e-05, 4.763e-06, 5.589e-07, -3.429e-09, -1.344e-09, 1.1e-10, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d21, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (285.248, 3.5, (1.76684, 46.82)),  # 1
        (20.074, 11.76, None),
        (-269.558, 0.25, (1.55389, 38.09)),
        (-95.687, 3.27, (1.88187, 40.79)),
        (35.217, 0.8, None),  # 5
        (33.379, 9.22, (1.69871, 47.23)),
        (22.433, 5.73, (1.77318, 28.06)),
        (276.442, d8, None),
        (37.821, 1.25, (1.84666, 23.78)),
        (19.478, 5.37, (1.58054, 49.99)),  # 10
        (-93.943, 4.66, None),
        (41.856, 2.81, (1.53389, 61.7)),
        (-107.463, d13, None),
        (INF, 2.2, None),  # 14: stop
        (-198.716, 1.0, (1.87595, 40.93)),  # 15
        (48.008, 2.59, None),
        (-26.534, 1.0, (1.62877, 43.36)),
        (-100.404, 0.15, None),
        (110.984, 4.29, (1.84521, 23.81)),
        (-20.833, 1.0, (1.83412, 32.29)),  # 20
        (-92.619, d21, None),
        (27.384, 7.46, (1.49782, 82.51)),
        (-81.909, 0.13, None),
        (57.701, 1.0, (1.86501, 30.28)),
        (22.148, 10.49, (1.48749, 70.4)),  # 25
        (-31.702, 2.32, None),
        (-24.258, 1.3, (1.86465, 30.12)),
        (-49.581, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8199411B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
