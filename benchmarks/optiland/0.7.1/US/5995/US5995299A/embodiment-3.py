"""Zoom lens, 7 elements, 36.61 to 68.39 mm, f/6 to 11.2. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (4.2469, 9.1236),
    2: (1.701, 29.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.12710643, -7.032027462e-05, -7.572450456e-07, -3.300966383e-08, 0.0),
    4: (-0.44487158, 0.0006288996, 1.154155508e-05, 4.808026727e-07, -3.713177367179e-08),
    11: (2.15033103, -0.0002729760726, 3.538484186e-06, -4.337401491e-07, 7.246317682542e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (5.712, 2.0, 1.50459),  # 1
        (38.416, 0.34, None),
        (-30.147, 1.91, 1.883),
        (5.101, 0.04, None),
        (5.168, 2.0, 1.497),  # 5
        (-19.739, 1.05, None),
        (-78.557, 1.57, 1.67741),
        (-10.483, 0.73, None),
        (INF, d9, None),
        (-29.24, 1.85, 1.67741),  # 10
        (-11.661, 1.54, None),
        (-7.247, 1.1, 1.883),
        (-19.243, 2.25, None),
        (-7.083, 1.5, 1.883),
        (-13.195, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5995299A/embodiment-3")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:8], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
