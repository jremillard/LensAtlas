"""US9398201B2/embodiment-8: zoom lens, 17 elements, 12.48 to 67.2 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d27, d29, d31, d33
    1: (12.48, 2.91212, 43.7258, 0.45, 16.7621, 8.0, 2.0983, 5.4423, 0.456, 14.000776),
    2: (28.9583, 2.91236, None, 18.5943, 5.2699, 2.9236, 3.6697, 9.552, 8.4273, 14.000526),
    3: (67.1996, 2.91207, None, 48.3326, 1.0, 1.5, 2.1023, 17.2418, 10.3639, 13.999984),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 1.80892e-05, -2.15932e-07, 3.43296e-09, -2.27876e-11, 7.40419e-14, -9.29925e-17),
    7: (0.0, -1.11122e-05, -3.22483e-07, 3.77212e-09, -6.28073e-12, 0.0, 0.0),
    18: (0.0, 3.16852e-05, 5.7909e-08, -6.87722e-11, 1.45094e-12, 0.0, 0.0),
    24: (0.0, -2.63349e-05, 8.77694e-08, -1.58505e-09, 1.1945e-11, 0.0, 0.0),
    25: (0.0, -1.39303e-06, 1.07626e-07, -1.94758e-09, 1.41853e-11, 0.0, 0.0),
    32: (0.0, 7.59943e-06, -1.33327e-07, 9.60265e-11, -1.11965e-12, 0.0, 0.0),
    33: (0.0, 1.03724e-05, -1.84573e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d27, d29, d31, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (227.6169, 2.0, (1.84666, 23.8)),  # 1
        (86.8116, 6.8702, (1.72916, 54.7)),
        (-1546.0188, 0.2, None),
        (63.9505, 5.1023, (1.72916, 54.7)),
        (158.7465, d5, None),  # 5
        (113.1832, 1.0, (1.80998, 40.9)),
        (12.9237, 9.7938, None),
        (-14.3773, 0.7, (1.618, 63.4)),
        (-50.651, 0.2804, None),
        (193.1077, 2.7142, (1.92286, 20.9)),  # 10
        (-24.4522, 0.3177, None),
        (-21.2961, 0.7, (2.001, 29.1)),
        (-42.7692, d13, None),
        (INF, d14, None),  # 14: stop
        (28.5543, 3.7173, (2.001, 29.1)),  # 15
        (127.4249, 1.6431, None),
        (-48.115, 1.0, (1.772, 50)),
        (1749.9558, 0.1999, None),
        (24.1291, 6.6461, (1.497, 81.6)),
        (-23.2696, 0.2, None),  # 20
        (463.8164, 0.6, (1.7552, 27.5)),
        (13.6322, 7.6299, (1.437, 95.1)),
        (28.4936, 1.8095, None),
        (21.6816, 4.2886, (1.55332, 71.7)),
        (-48.9916, 0.9524, None),  # 25
        (226.2428, 1.4899, (1.497, 81.6)),
        (-91.4547, d27, None),
        (42.5142, 0.7, (1.72916, 54.7)),
        (21.8084, d29, None),
        (-56.4368, 0.8, (1.59349, 67)),  # 30
        (-63.6511, d31, None),
        (135.1071, 3.5, (1.68893, 31.1)),
        (-490.7662, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9398201B2/embodiment-8")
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
