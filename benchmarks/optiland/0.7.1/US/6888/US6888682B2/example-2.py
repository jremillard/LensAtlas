"""Wide zoom projector lens 20.5 to 39.77 mm, F/2.07 to F/2.9, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2000.0  # of the object

POSITIONS = {  # d10, d20
    1: (26.28, 38.0),
    2: (12.77, 47.57),
    3: (2.0, 62.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (389.395, 7.31879e-05, -1.94798e-07, 6.63439e-10, -8.31076e-13),
    4: (18.0617, 6.5665e-05, -2.76611e-07, 1.05738e-09, -2.7429e-12),
    11: (0.644345, -4.45869e-06, -5.0187e-09, -1.71719e-13, -2.01427e-14),
    12: (-5.26651, 1.00175e-05, -3.4776e-09, 0.0, 0.0),
    19: (-100.0, 4.08166e-06, -1.1753e-08, 1.85982e-10, -1.62667e-13),
    20: (-16.1748, -3.44867e-05, 1.99889e-07, -6.39136e-10, 1.24645e-12),
}  # fmt: skip


def rows(d10, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (42.336, 1.8, 1.8042),  # 1
        (20.47, 5.37, None),
        (1395.401, 4.9, 1.50914),
        (4122.679, 12.8, None),
        (-25.058, 1.5, 1.497),  # 5
        (628.979, 0.2, None),
        (68.401, 3.12, 1.80518),
        (-213.323, 6.57, None),
        (-19.207, 1.2, 1.58913),
        (-24.216, d10, None),  # 10
        (25.653, 6.78, 1.6935),
        (-57.172, 0.2, None),
        (115.192, 3.25, 1.6968),
        (-78.903, 1.0, 1.59551),
        (28.413, 6.37, None),  # 15
        (-26.72, 2.0, 1.6727),
        (71.919, 6.2, 1.497),
        (-27.589, 0.2, None),
        (-500.0, 3.79, 1.48749),
        (-32.727, d20, None),  # 20
        (-100.0, 3.5, 1.834),
        (-44.0, 0.7, None),
        (INF, 3.0, 1.5168),
        (INF, 0.432, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888682B2/example-2")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
