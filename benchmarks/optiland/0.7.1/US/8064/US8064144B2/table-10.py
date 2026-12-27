"""US8064144B2/table-10: zoom lens, 11 elements, 4.667 to 89.839 mm, f/2.92 to 4.75. Optiland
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
    1: (4.6667, 2.91703, 39.042, 0.6, 28.5134, 5.0635, 6.731, 0.880783),
    2: (30.0051, 3.53914, None, 24.2513, 4.2216, 2.2496, 13.0677, 0.878662),
    3: (89.839, 4.75267, None, 32.4604, 2.188, 20.6447, 3.4617, 0.906027),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.26403e-05, -3.24464e-07, 5.16296e-09, -7.88014e-11),
    16: (0.0, -2.12912e-04, -1.22648e-06, -2.48503e-07, 6.2035e-09),
    19: (0.0, -8.34287e-05, 2.95627e-06, -6.11855e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (43.82438, 1.15, (2.2, 24)),  # 1
        (31.02039, 5.279, (1.497, 81.6)),
        (658.4495, 0.15, None),
        (28.52422, 3.6159, (1.75034, 48.7)),
        (68.4896, d5, None),  # 5
        (29.56473, 0.7, (2, 40)),
        (8.61895, 3.9087, None),
        (-51.68615, 0.8, (2, 40)),
        (11.64585, 1.1186, None),
        (14.4052, 1.9973, (1.99537, 20.7)),  # 10
        (499.61576, 0.3, None),
        (INF, d12, None),
        (INF, 1.2, None),  # 13: stop
        (8.59978, 1.7489, (1.74441, 49.9)),
        (227.60274, 0.7949, None),  # 15
        (10.68361, 2.2013, (1.7672, 46)),
        (-8.54791, 0.5274, (1.80467, 31.9)),
        (5.91886, d18, None),
        (13.4702, 2.5, (1.49264, 69.8)),
        (-13.34321, 0.45, (1.8385, 24)),  # 20
        (-19.19175, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8064144B2/table-10")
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
