"""US10234663B2/example-2: zoom lens, 19 elements, 9.27 to 130.952 mm, f/4.12 to 5.81. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d16, d28, d31
    1: (9.27006, 4.12, 42.67385, 2.1, 23.62886, 2.4061, 3.89404, 1.5, 13.93882),
    2: (60.50093, 5.77, None, 37.01608, 5.00952, 3.40014, 2.9, 16.70292, 26.921823),
    3: (130.95187, 5.81, None, 47.51778, 2.2, 1.8, 4.50014, 20.53836, 28.938088),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-10.0, 3.41888e-05, -2.73054e-08, -3.06893e-09, 3.86737e-11, -1.6923e-13),
    28: (0.0, -6.20378e-05, -2.88775e-07, 3.11023e-09, -4.32584e-11, 0.0),
    31: (0.0, 2.66064e-05, 1.04446e-07, -5.78528e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d28, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (141.5341, 1.635, (1.95, 29.37)),  # 1
        (42.4212, 8.4111, (1.49782, 82.57)),
        (-315.7583, 0.1, None),
        (44.6738, 4.8257, (1.83481, 42.73)),
        (329.2991, d5, None),  # 5
        (500.0, 1.0, (1.851348, 40.1)),
        (9.1215, 4.1187, None),
        (-36.3703, 1.0, (1.90366, 31.27)),
        (36.831, 0.5585, None),
        (20.9196, 4.4577, (1.80809, 22.74)),  # 10
        (-11.3592, 1.0, (1.883, 40.66)),
        (231.482, d12, None),
        (INF, d13, None),  # 13: stop
        (27.6206, 1.0, (1.883, 40.66)),
        (13.6993, 3.2013, (1.59319, 67.9)),  # 15
        (-42.3833, d16, None),
        (13.2112, 9.505, (1.717, 47.97)),
        (-49.0716, 1.0, (1.883, 40.66)),
        (11.5987, 2.0, None),
        (23.551, 3.3277, (1.5168, 63.88)),  # 20
        (-10.5463, 1.0, (1.85026, 32.35)),
        (-17.4426, 1.5, None),
        (-39.5142, 1.0, (1.95, 29.37)),
        (14.3546, 3.3123, (1.6727, 32.18)),
        (-31.7031, 1.0351, None),  # 25
        (20.4892, 5.4304, (1.58144, 40.98)),
        (-9.0024, 1.0, (1.820798, 42.71)),
        (-40.3228, d28, None),
        (-59.5141, 1.1354, (1.49782, 82.57)),
        (-26.1606, 1.0, (1.83441, 37.28)),  # 30
        (-50.8846, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10234663B2/example-2")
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
