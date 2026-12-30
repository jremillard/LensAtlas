"""Zoom viewfinder, angular magnification 0.41 to 1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (12.4992, 1.0128, 8.5638),
    2: (4.4936, 10.0444, 7.5378),
    3: (0.2436, 0.6956, 21.1132),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.078855, 0.00014534, -1.5922e-07, -2.8949e-11, -3.5616e-15),
    4: (-0.112712, 0.00032601, 8.2009e-06, -3.0989e-07, 3.0648e-09),
    5: (-0.262877, 7.4672e-06, -5.3242e-07, -7.9391e-11, -9.302e-15),
    8: (-1.537412, -0.00013307, 1.5166e-06, 1.1678e-08, -1.3903e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-10.078, 0.8, 1.58364),  # 1
        (43.9042, d2, None),
        (15.5381, 2.5, 1.49023),
        (-8.2847, d4, None),
        (7.5501, 4.5608, 1.49023),  # 5
        (6.4093, d6, None),
        (12.8, 26.8, 1.49023),
        (-8.985, 16.0, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6362924B1/embodiment-1")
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
out["fo_1"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
out["fo_2"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
out["fo_3"] = focal_length(build(table[0:6], first=1))
print(json.dumps(out))
