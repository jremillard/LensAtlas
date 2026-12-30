"""Zoom lens, 6 elements, 36.3 to 68.2 mm, f/5.6 to 10.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (6.6254, 7.5239),
    2: (1.42, 28.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (83.34670923, -0.0001816053565, 7.584823996e-06, -6.314177143e-07, 4.289681475e-08),
    12: (0.1069475, 0.0001342305619, -5.05139552e-06, 4.306722647e-08, -2.645042034e-11),
    13: (-0.58170711, 0.0001338778702, 5.92095959e-07, -5.496570198e-08, 5.394800516e-10),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (5.887, 2.0, 1.497),  # 1
        (34.081, 1.04, None),
        (-54.884, 1.3013, 1.883),
        (5.187, 0.03, None),
        (5.223, 1.84, 1.48749),  # 5
        (-194.43, 0.18, None),
        (-23.783, 1.37, 1.75211),
        (-9.31, 0.95, None),
        (INF, 0.9, None),
        (INF, d10, None),  # 10
        (-11.517, 2.25, 1.59551),
        (-8.73, 4.4, None),
        (-6.755, 0.9, 1.72916),
        (-31.878, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5995299A/embodiment-1")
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
