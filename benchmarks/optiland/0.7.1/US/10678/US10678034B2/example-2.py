"""US10678034B2/example-2: zoom lens, 17 elements, 16.4 to 34 mm, f/2.9 to 2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d13, d15, d23, d31
    1: (16.4, 2.9, 53.8, 25.186, 7.484, 3.0, 12.405, 27.338),
    2: (23.5, 2.89, None, 11.39, 7.667, 11.823, 6.515, 34.304),
    3: (34.0, 2.89, None, 2.0, 5.628, 16.426, 1.2, 48.377),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.06028e-06, 1.59159e-09, -7.12097e-12, 6.57046e-15),
    2: (-1.0, 6.6106e-06, -1.49507e-09, 8.61304e-11, -2.65762e-13),
    3: (0.0, -3.92122e-06, -4.32274e-09, 3.03947e-11, -1.42986e-13),
    23: (0.0, -1.67719e-06, -3.27153e-09, 3.18352e-11, -8.3399e-14),
    31: (0.0, 8.8994e-06, -7.38491e-09, 2.38442e-11, -1.8691e-13),
}  # fmt: skip


def rows(d8, d13, d15, d23, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (155.70823, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 13.373, None),
        (-200.0, 1.8, (1.7669, 46.9)),
        (150.01535, 2.786, None),
        (-91.03331, 1.7, (1.49782, 82.6)),  # 5
        (143.99051, 1.2, None),
        (58.46345, 4.345, (1.7552, 27.6)),
        (-434.09219, d8, None),
        (63.66223, 3.791, (1.57957, 53.7)),
        (-122.54394, 0.1, None),  # 10
        (62.33486, 1.4, (1.84666, 23.8)),
        (22.85521, 4.835, (1.60342, 38)),
        (130.87641, d13, None),
        (64.13663, 4.239, (1.49782, 82.6)),
        (-84.26911, d15, None),  # 15
        (INF, 3.263, None),  # 16: stop
        (-45.56608, 1.0, (1.804, 46.6)),
        (3172.2567, 0.1, None),
        (102.14214, 2.827, (1.84666, 23.8)),
        (-141.92393, 2.0, None),  # 20
        (-108.76161, 1.0, (1.804, 46.6)),
        (29.84706, 3.696, (1.80518, 25.4)),
        (110.495, d23, None),
        (33.4127, 8.825, (1.49782, 82.6)),
        (-24.42987, 1.5, (1.8044, 39.6)),  # 25
        (-40.93874, 0.1, None),
        (30.63415, 1.5, (1.801, 34.9)),
        (16.29239, 13.887, (1.49782, 82.6)),
        (-35.27572, 1.938, None),
        (-31.58375, 2.0, (1.80604, 40.7)),  # 30
        (-200.0, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10678034B2/example-2")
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
