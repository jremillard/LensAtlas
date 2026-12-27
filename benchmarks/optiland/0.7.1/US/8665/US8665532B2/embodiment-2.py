"""US8665532B2/embodiment-2: zoom lens, 11 elements, 5.176 to 38.975 mm, f/3.42 to 6.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (5.1761, 3.42225, 39.8157, 0.3, 15.0185, 5.6821, 2.2253, 0.592314),
    2: (14.2159, 4.40672, None, 7.0803, 5.067, 6.9912, 5.5454, 0.570417),
    3: (38.975, 6.12803, None, 13.4662, 0.603, 16.066, 3.0414, 0.495623),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 6.25974e-05, -3.75623e-05, 6.18415e-06, -5.10504e-07, 2.05297e-08, -3.3433e-10),
    12: (1.20353, -8.04162e-04, -6.13735e-05, 3.71526e-05, -1.30145e-05, 2.02836e-06, -1.21635e-07),
    13: (0.0, 1.82446e-03, 7.17589e-05, 5.0092e-05, -1.70199e-05, 3.15885e-06, -1.96339e-07),
    18: (0.0, -4.13378e-04, -4.29362e-05, 2.54503e-06, 1.47825e-07, -2.99676e-08, 8.23331e-10),
    19: (0.0, -4.80811e-04, -5.88279e-05, 4.96823e-06, -1.11215e-07, -1.58118e-08, 5.54189e-10),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (16.2952, 0.5, (1.92286, 20.9)),  # 1
        (10.7789, 0.01, (1.56732, 42.8)),
        (10.7789, 3.068, (1.70154, 41.1)),
        (148.3706, d4, None),
        (115.9612, 0.3, (1.8047, 41)),  # 5
        (5.3921, 2.7939, None),
        (-22.0153, 0.4, (1.72916, 54.7)),
        (25.4445, 0.15, None),
        (11.5411, 1.0355, (2.00272, 19.3)),
        (39.1958, d10, None),  # 10
        (INF, 0.625, None),  # 11: stop
        (5.0716, 2.4607, (1.51845, 70)),
        (-23.1974, 0.15, None),
        (4.9854, 1.7446, (1.6727, 32.2)),
        (-19.3598, 0.01, (1.56732, 42.8)),  # 15
        (-19.3598, 0.3, (1.84666, 23.8)),
        (3.7146, d17, None),
        (10.6451, 1.5524, (1.52996, 55.8)),
        (70.9917, d19, None),
        (INF, 0.78, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665532B2/embodiment-2")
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
