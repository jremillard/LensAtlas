"""US10295802B2/example-3: zoom lens, 14 elements, 3.858 to 54.586 mm, f/1.62 to 3.74. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19, d27
    1: (3.858, 1.616, 46.8, 0.701, 38.792, 25.31, 1.806, 3.3, 3.498632),
    2: (13.681, 2.718, None, 19.946, 19.547, 5.263, 8.048, 17.105, 3.498346),
    3: (54.586, 3.743, None, 37.993, 1.5, 1.201, 22.22, 6.995, 3.498561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, 1.5897e-04, -4.6243e-06, 6.0294e-08, -4.3744e-10, 1.4215e-12, 0.0),
    9: (0.0, 5.4622e-05, -4.8681e-06, 6.2006e-08, -4.3749e-10, 1.3677e-12, 0.0),
    13: (0.0, -8.0152e-07, -3.4395e-07, 9.0517e-09, -1.4953e-10, 9.3464e-13, 0.0),
    14: (0.0, 2.4705e-05, -4.0759e-07, 1.0962e-08, -2.0152e-10, 1.4434e-12, 0.0),
    18: (0.0, 1.5541e-04, -6.7393e-06, 2.3846e-07, -5.0744e-09, 5.5675e-11, 0.0),
    19: (0.0, 1.4156e-04, -9.5105e-06, 3.6964e-07, -8.929e-09, 1.0492e-10, 0.0),
    20: (0.0, -4e-05, -8e-07, 2.45e-08, -4.03e-10, 1.6334e-12, 9.555e-15),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (96.913, 1.6, (1.92119, 23.96)),  # 1
        (35.025, 6.931, (1.51633, 64.14)),
        (275.273, 0.25, None),
        (42.405, 4.6, (1.91082, 35.25)),
        (264.575, d5, None),  # 5
        (264.575, 0.95, (1.788, 47.37)),
        (10.9, 5.812, None),
        (-120.313, 0.8, (1.85135, 40.1)),
        (15.518, 5.151, None),
        (45.483, 2.7, (1.92286, 20.88)),  # 10
        (-120.498, d11, None),
        (INF, d12, None),  # 12: stop
        (19.628, 4.725, (1.8061, 40.88)),
        (-850.0, 5.541, None),
        (28.431, 0.65, (1.85478, 24.8)),  # 15
        (10.174, 5.15, (1.497, 81.54)),
        (-30.905, d17, None),
        (-58.733, 0.7, (1.58313, 59.38)),
        (11.744, d19, None),
        (13.004, 3.8, (1.58313, 59.38)),  # 20
        (-25.125, 0.5, (1.60562, 43.7)),
        (-850.0, 3.5, None),
        (18.32, 0.6, (2.001, 29.13)),
        (8.4, 5.727, (1.63854, 55.38)),
        (-31.484, 1.986, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10295802B2/example-3")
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
