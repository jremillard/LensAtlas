"""US8212913B2/table-45: zoom lens, 11 elements, 4.753 to 82.545 mm, f/2.92 to 4.58. Optiland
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
    1: (4.7535, 2.91632, 38.5729, 0.6, 30.4225, 7.1164, 5.6389, 0.881646),
    2: (33.0068, 3.40741, None, 25.7167, 3.7366, 5.2988, 12.0307, 0.877166),
    3: (82.5448, 4.58326, None, 31.984, 2.1, 20.8442, 3.4581, 0.902115),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.25902e-06, -4.4233e-07, 5.29636e-09, -4.31002e-11),
    16: (0.0, -2.27404e-04, -2.77685e-06, -1.35222e-07, 2.23934e-09),
    19: (0.0, -5.38557e-05, 2.04635e-06, -3.36452e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (49.86175, 1.15, (2.2, 24)),  # 1
        (33.5848, 4.7749, (1.497, 81.6)),
        (-1440.30841, 0.15, None),
        (29.61518, 3.4468, (1.7574, 47.6)),
        (80.22125, d5, None),  # 5
        (25.61075, 0.7, (2, 40)),
        (8.56646, 4.2794, None),
        (-19.98111, 0.8, (2, 40)),
        (18.92597, 1.4494, None),
        (23.39905, 1.7393, (1.99537, 20.7)),  # 10
        (-57.02638, 0.3, None),
        (INF, d12, None),
        (INF, 1.2, None),  # 13: stop
        (8.66667, 1.862, (1.74753, 49.3)),
        (227.60274, 0.9886, None),  # 15
        (10.56566, 2.0707, (1.77152, 45.4)),
        (-10.79646, 0.611, (1.80912, 30.5)),
        (5.83639, d18, None),
        (12.75563, 2.5, (1.487, 70.4)),
        (-13.32082, 0.45, (1.847, 23.8)),  # 20
        (-20.84567, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8212913B2/table-45")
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
