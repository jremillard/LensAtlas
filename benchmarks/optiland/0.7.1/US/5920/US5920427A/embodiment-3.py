"""Zoom viewfinder, angular magnification 0.4 to 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8
    1: (9.112, 6.151, 2.534, 0.8),
    2: (2.438, 6.494, 7.772, 1.894),
    3: (0.8, 0.8, 14.443, 2.556),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00047304, -1.5521e-05, -4.7525e-07),
    4: (0.0, 0.0011895, 3.8376e-05, 1.0896e-06),
    5: (0.0, -0.00033274, 2.955e-06, -2.5211e-07),
    7: (0.4227, -0.00016225, -6.9102e-06, 4.2265e-07),
    14: (8.8576, 0.00010586, -6.8625e-08, 8.7465e-09),
}  # fmt: skip


def rows(d2, d4, d6, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-13.509, 1.0, 1.58423),  # 1
        (7.82, d2, None),
        (5.553, 2.5, 1.49241),
        (18.121, d4, None),
        (10.154, 2.5, 1.49241),  # 5
        (-12.697, d6, None),
        (-13.158, 1.0, 1.58423),
        (-298.71, d8, None),
        (INF, 13.0, 1.5254),
        (INF, 1.0, None),  # 10
        (11.788, 29.5, 1.5254),
        (INF, 1.1, None),
        (13.977, 3.0, 1.49241),
        (-36.939, 17.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5920427A/embodiment-3")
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
out["fo_1"] = focal_length(build(table[0:8], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
out["fo_2"] = focal_length(build(table[0:8], first=1))
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
out["fo_3"] = focal_length(build(table[0:8], first=1))
print(json.dumps(out))
