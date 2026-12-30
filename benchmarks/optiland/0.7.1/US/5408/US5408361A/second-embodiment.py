"""Zoom viewfinder, angular magnification 0.368 to 0.963. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10
    1: (0.263, 8.287, 3.58, 0.67),
    2: (8.287, 0.263, 3.58, 0.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.049, -7.25e-05, -9.19e-07, 7.03e-10),
    4: (-0.18, -7.21e-05, 4.01e-06, 1.91e-06),
    5: (-0.518, -6.29e-05, 9.17e-05, 8.11e-07),
    10: (2.328, 0.000613, 7.96e-06, 0.0),
    13: (-29.343, 0.000245, -3.88e-06, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (20.063, 2.69, 1.49154),  # 1
        (-27.373, d2, None),
        (14.004, 1.04, 1.49154),
        (4.418, 2.82, None),
        (-4.938, 1.03, 1.49154),  # 5
        (-9.726, d6, None),
        (10.101, 2.13, 1.49154),
        (-29.529, d8, None),
        (17.798, 2.52, 1.49154),
        (-13.587, d10, None),  # 10
        (INF, 14.79, 1.49154),
        (INF, 4.22, None),
        (15.957, 27.5, 1.49154),
        (INF, 0.3, None),
        (36.904, 2.2, 1.49154),  # 15
        (-18.301, 15.0, None),
        (INF, 0.0, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5408361A/second-embodiment")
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
out["fobj_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
out["fobj_2"] = focal_length(build(table[0:10], first=1))
print(json.dumps(out))
