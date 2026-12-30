"""Zoom viewfinder, angular magnification 0.4 to 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (9.827, 4.319, 4.467),
    2: (2.805, 6.012, 9.795),
    3: (0.8, 0.8, 17.014),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00040966, -7.0073e-06, -9.6883e-08),
    4: (5.8567, 0.00011218, 2.8756e-06, 1.4969e-07),
    5: (0.0, -0.00032893, -5.1321e-07, -1.6715e-08),
    7: (1.9537, -1.2601e-05, 2.8742e-05, 0.0),
    11: (0.2952, 0.00014628, 5.1635e-06, 0.0),
    12: (3.4032, 0.00027379, 6.8191e-06, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-13.899, 1.0, 1.58423),  # 1
        (7.756, d2, None),
        (10.337, 2.0, 1.49241),
        (-43.636, d4, None),
        (10.203, 2.6, 1.49241),  # 5
        (-13.386, d6, None),
        (-8.642, 13.0, 1.5254),
        (INF, 1.0, None),
        (13.746, 29.5, 1.5254),
        (INF, 1.0, None),  # 10
        (13.954, 3.5, 1.49241),
        (-36.629, 17.0, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5920427A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
out["f1"] = focal_length(build(table[0:2], first=1))
out["f3"] = focal_length(build(table[4:6], first=5))
out["fo_1"] = focal_length(build(table[0:7], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
out["fo_2"] = focal_length(build(table[0:7], first=1))
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
out["fo_3"] = focal_length(build(table[0:7], first=1))
print(json.dumps(out))
