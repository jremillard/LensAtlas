"""Wide-angle lens, 6 elements, 3.251 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.35458

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-21.172, 0.11153, -0.058722, 0.033985, -0.015362, 0.0049564, -0.0010515, 0.00013375, -8.9013e-06, 2.1951e-07),
    3: (-66.257, 0.15084, -0.066538, 0.038264, -0.0017291, -0.018239, 0.01657, -0.0068856, 0.0013931, -0.00011173),
    4: (-0.62105, 0.016964, -0.14262, 0.62848, -1.9729, 3.6739, -4.2265, 2.9015, -1.0748, 0.16418),
    5: (-42.836, 0.011588, -0.11397, 0.56465, -2.4623, 6.2754, -9.7374, 9.0147, -4.5142, 0.93359),
    7: (-80.0, -0.033293, -0.063635, -0.072675, 0.55863, -2.299, 4.8036, -5.5953, 3.1229, -0.53718),
    8: (-2.2683, 0.058998, -0.52771, 1.5435, -4.2246, 8.3826, -11.094, 9.1637, -4.2754, 0.85621),
    9: (-29.671, -0.15909, 0.1593, -0.51604, 1.0695, -1.531, 1.4927, -0.9247, 0.32302, -0.048161),
    10: (-26.713, -0.011811, -0.020167, 0.010959, -0.00060687, 0.00085886, -0.0019329, 0.0010657, -0.00024596, 2.0892e-05),
    11: (-3.9624, -0.040134, 0.037083, -0.051562, 0.072059, -0.057455, 0.025647, -0.006423, 0.00084575, -4.5667e-05),
    12: (-1.455, 0.11119, -0.16305, 0.14104, -0.087063, 0.037061, -0.010305, 0.0017805, -0.00017395, 7.3604e-06),
    13: (-6.2389, -0.058613, 0.0089785, 0.00096903, -0.00072204, 0.00015837, -1.913e-05, 1.3458e-06, -5.1681e-08, 8.3924e-10),
    14: (-4.457, -0.036611, 0.0099315, -0.0019938, 0.0002803, -2.679e-05, 1.6486e-06, -6.1261e-08, 1.2407e-09, -1.0474e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.875, None),  # 1
    (-5.647, 0.359, 1.5346),
    (-30.655, 1.021, None),
    (2.849, 0.334, 1.5444),
    (7.182, 0.161, None),  # 5
    (INF, 0.114, None),  # 6: stop
    (-61.41, 0.762, 1.5444),
    (-1.396, 0.02, None),
    (17.841, 0.255, 1.64),
    (2.233, 0.539, None),  # 10
    (-4.025, 1.552, 1.5444),
    (-1.016, 0.284, None),
    (7.607, 0.569, 1.5876),
    (1.026, 0.607, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.577, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12032130B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=61.19)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
