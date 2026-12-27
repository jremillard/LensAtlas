"""US10018814B2/example-4: zoom lens, 20 elements, 24.7 to 82.45 mm, f/2.88 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d28, d31, d35
    1: (24.7, 2.88, 41.2, 1.5, 23.482, 9.211, 2.0, 3.868, 24.715),
    2: (49.5, 3.61, None, 14.376, 6.861, 7.842, 8.508, 3.841, 33.738),
    3: (82.45, 4.12, None, 30.144, 1.5, 9.211, 8.464, 3.763, 43.584),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.01851e-05, -2.3847e-08, 4.98807e-11, -9.80153e-14, 1.3416e-16),
    14: (0.0, -4.8158e-06, -8.49768e-09, -2.93682e-11, 0.0, 0.0),
    15: (0.0, -8.9946e-06, -2.39078e-09, -4.17876e-12, 0.0, 0.0),
    31: (0.0, 1.13063e-06, -1.26643e-08, 6.92538e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d28, d31, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (378.17737, 2.0, (1.92286, 20.9)),  # 1
        (118.11934, 5.844, (1.59319, 67.9)),
        (-500.0, 0.1, None),
        (51.63655, 5.92, (1.755, 52.3)),
        (141.87634, d5, None),  # 5
        (158.15149, 0.1, (1.56093, 36.6)),
        (102.00883, 1.25, (1.83481, 42.7)),
        (15.2216, 9.303, None),
        (-29.63785, 1.0, (1.804, 46.6)),
        (-225.21525, 0.104, None),  # 10
        (119.10029, 5.891, (1.80809, 22.7)),
        (-24.72064, 0.782, None),
        (-21.10048, 1.2, (1.88202, 37.2)),
        (-47.00882, d14, None),
        (109.65633, 2.066, (1.72903, 54)),  # 15
        (-215.77979, 1.0, None),
        (INF, 1.0, None),  # 17: stop
        (33.67783, 1.0, (1.71999, 50.3)),
        (20.98173, 5.562, (1.49782, 82.6)),
        (-304.24111, 0.1, None),  # 20
        (43.99361, 4.136, (1.48749, 70.3)),
        (-73.22133, 0.1, None),
        (94.72252, 4.517, (1.95, 29.4)),
        (-30.47819, 1.0, (1.79504, 28.7)),
        (21.31, d25, None),  # 25
        (42.90428, 5.891, (1.58313, 59.4)),
        (-19.57454, 1.0, (1.79504, 28.7)),
        (-36.90143, d28, None),
        (-156.74405, 3.568, (1.84666, 23.8)),
        (-23.21215, 1.0, (1.76801, 49.2)),  # 30
        (33.50218, d31, None),
        (32.35097, 9.84, (1.49782, 82.6)),
        (-21.82936, 1.696, None),
        (-20.79382, 1.35, (1.90366, 31.3)),
        (-59.98623, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10018814B2/example-4")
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
