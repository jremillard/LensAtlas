"""US10114201B2/example-2: zoom lens, 12 elements, 4.197 to 23.904 mm, f/1.65 to 3.43. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d9, d18, d20, d22
    1: (4.1966, 1.64659, 31.0602, 34.1496, 1.6271, 2.49, 5.403567),
    2: (10.2824, 2.36958, None, 9.8044, 6.0477, 5.9849, 5.403473),
    3: (23.9042, 3.42633, None, 0.4, 12.7331, 14.3676, 5.403684),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.0112535, -3.93251e-05, 5.25752e-08, -2.13464e-09, 1.69349e-11, -6.89571e-14),
    10: (0.0, -5.02119e-05, -5.25951e-07, 1.4617e-08, -2.12088e-10, 0.0),
    11: (0.0, 6.50935e-05, -6.56459e-07, 1.72763e-08, -2.31591e-10, 0.0),
    19: (0.0, -8.51221e-04, 5.4829e-05, -2.04718e-06, 3.39677e-08, 0.0),
    20: (0.0, -9.97137e-04, 6.46414e-05, -2.81691e-06, 4.92889e-08, 1.85e-10),
    21: (0.0, 1.03098e-04, -1.27352e-06, 1.52294e-07, -2.05158e-09, 0.0),
    22: (0.0, 1.86735e-04, -3.27827e-06, 2.46611e-07, -3.42263e-09, 0.0),
}  # fmt: skip


def rows(d9, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (44.2231, 1.4, (1.7725, 49.6)),  # 1
        (12.9078, 7.0761, None),
        (-168.801, 1.0, (1.80755, 40.9)),
        (16.376, 1.1703, None),
        (29.0282, 0.85, (1.48749, 70.4)),  # 5
        (17.5367, 4.2916, (1.92286, 20.9)),
        (1850.9574, 2.3365, None),
        (-20.6826, 0.75, (1.7725, 49.6)),
        (-56.759, d9, None),
        (15.7926, 4.4562, (1.55352, 71.4)),  # 10
        (-36.0997, 1.6402, None),
        (INF, 1.5577, None),  # 12: stop
        (46.9546, 0.7, (1.834, 37.3)),
        (13.5148, 5.8445, (1.497, 81.6)),
        (-15.7205, 0.2, None),  # 15
        (18.5903, 3.7624, (1.59282, 68.6)),
        (-21.5776, 0.6, (1.834, 37.3)),
        (84.9791, d18, None),
        (58.5672, 0.7, (1.684, 31.3)),
        (7.586, d20, None),  # 20
        (22.186, 3.5427, (1.81607, 24.1)),
        (-27.994, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10114201B2/example-2")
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
