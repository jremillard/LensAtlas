"""US8018659B2/example-7: zoom lens, 12 elements, 6.054 to 29.959 mm, f/3.58 to 5.9. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d19, d21
    1: (6.05384, 3.5818, 36.7, 0.69744, 8.75348, 6.58723, 3.86314, 4.89004),
    2: (13.53302, 3.9354, 15.5, 5.70509, 3.75399, 5.51434, 4.16093, 5.66351),
    3: (29.95922, 5.9, 7.1, 8.0362, 1.41439, 1.20483, 12.63108, 1.50446),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3202, 1.2174e-05, 6.3672e-08, -6.8681e-10),
    11: (-0.2788, 3.9206e-04, -5.736e-05, 2.8799e-06),
    12: (-1.0, 2e-04, 0.0, 0.0),
    13: (0.0225, 3.0156e-04, -4.7185e-05, 2.8163e-06),
    15: (-0.5926, -3.5989e-05, -7.2139e-07, 1.171e-06),
    16: (-0.7618, 4.1404e-04, -1.0699e-06, 1.5036e-06),
    20: (-0.7017, -1.5674e-04, 6.6734e-06, -3.1995e-07),
}  # fmt: skip


def rows(d8, d13, d14, d19, d21):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (70.9333, 1.0, (2.14352, 17.77)),  # 1
        (13.8272, 1.7, None),
        (INF, 9.8, (2.14352, 17.77)),
        (INF, 0.2, None),
        (40.801, 2.2, (1.7432, 49.34)),  # 5
        (-23.9074, 0.15, None),
        (17.1132, 1.8, (1.8061, 40.92)),
        (-518.0523, d8, None),
        (-27.8003, 0.5, (1.816, 46.62)),
        (12.0815, 0.9, None),  # 10
        (-15.446, 0.6, (1.6935, 53.21)),
        (10.824, 0.5, (1.73, 16.5)),
        (141.6381, d13, None),
        (INF, d14, None),  # 14: stop
        (6.223, 2.5, (1.83481, 42.71)),  # 15
        (-23.3251, 0.15, None),
        (10.1846, 1.6, (1.6968, 55.53)),
        (-24.9318, 0.5, (2.00069, 25.46)),
        (4.3329, d19, None),
        (8.9455, 1.6, (1.5254, 56.25)),  # 20
        (26.3255, d21, None),
        (-49.4362, 0.6, (2.14352, 17.77)),
        (20.079, 2.0, (1.51633, 64.14)),
        (-9.8555, 0.6, None),
        (INF, 0.8, (1.51633, 64.14)),  # 25
        (INF, 0.501, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-7")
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
