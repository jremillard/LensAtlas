"""US10185130B2/example-2: zoom lens, 20 elements, 9.27 to 130.952 mm, f/3.59 to 5.68. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d27, d33, d35
    1: (9.27014, 3.59, 42.56336, 2.00004, 26.52876, 1.4996, 2.49961, 13.850999),
    2: (35.18344, 4.79, None, 28.13283, 8.54977, 3.51536, 19.00799, 13.851656),
    3: (130.95207, 5.68, None, 49.85756, 1.50011, 1.49981, 34.21187, 13.851626),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-9.7454, 2.25905e-05, 1.19617e-07, -4.53045e-09, 3.58335e-11, -1.0604e-13),
    11: (10.0, -5.72909e-05, -2.83675e-07, -4.14714e-10, -6.09625e-11, 0.0),
    19: (0.0, -9.91318e-06, -1.59863e-07, 6.78573e-09, -5.85391e-11, 0.0),
    24: (0.0, 4.62032e-05, 1.66004e-07, 1.04366e-09, -3.63478e-11, 0.0),
    35: (0.0, 4.27991e-05, 5.83932e-08, -3.84157e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d27, d33, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (144.9227, 1.635, (1.90366, 31.27)),  # 1
        (46.4543, 7.618, (1.49782, 82.57)),
        (-280.8281, 0.1, None),
        (45.6286, 4.5089, (1.804, 46.6)),
        (218.0774, d5, None),  # 5
        (500.0, 0.1, (1.55389, 38.09)),
        (201.2901, 1.0, (1.883, 40.66)),
        (8.9082, 4.3024, None),
        (-176.6896, 4.5658, (1.80809, 22.74)),
        (-10.0014, 1.0, (1.85135, 40.1)),  # 10
        (-200.0095, d11, None),
        (INF, 0.9999, None),  # 12: stop
        (23.8529, 1.8095, (1.58913, 61.22)),
        (486.6979, 0.1519, None),
        (15.8304, 2.0358, (1.48749, 70.31)),  # 15
        (-215.8847, 1.8715, None),
        (-29.0336, 2.6709, (1.90366, 31.27)),
        (-9.9974, 1.0, (1.80139, 45.46)),
        (41.4658, 1.8, None),
        (60.1509, 3.0715, (1.59319, 67.9)),  # 20
        (-10.4089, 0.9998, (2.00069, 25.46)),
        (-16.9605, 0.0998, None),
        (489.2464, 1.6386, (1.85135, 40.1)),
        (70.3131, 5.899, None),
        (15.285, 1.0, (2.001, 29.14)),  # 25
        (10.6499, 3.7035, (1.618, 63.34)),
        (-78.8215, d27, None),
        (-77.1108, 1.0, (1.883, 40.66)),
        (19.2328, 1.7995, None),
        (-28.7053, 1.0, (1.90265, 35.73)),  # 30
        (-58.4684, 0.2013, None),
        (27.7625, 2.4973, (1.69895, 30.13)),
        (-42.909, d33, None),
        (-45.3546, 0.9996, (1.58313, 59.44)),
        (-30.7592, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185130B2/example-2")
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
