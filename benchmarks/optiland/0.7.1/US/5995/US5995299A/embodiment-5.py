"""Zoom lens, 7 elements, 36.37 to 68.18 mm, f/5.6 to 10.5. Optiland 0.7.1.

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
    1: (4.3212, 9.2869),
    2: (1.701, 30.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.63755176, 0.0002938219693, -5.878737014e-06, 9.549890177e-07, -5.609019098e-08),
    11: (1.29130022, -0.0002119376201, -2.308779558e-06, -1.169994613e-07, 6.40815876e-10),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (6.888, 2.0, 1.51823),  # 1
        (57.476, 0.4, None),
        (-22.883, 2.14, 1.883),
        (6.932, 0.06, None),
        (7.697, 1.86, 1.497),  # 5
        (-15.643, 1.57, None),
        (204.291, 1.58, 1.6165),
        (-11.431, 0.78, None),
        (INF, d9, None),
        (-24.897, 1.85, 1.67742),  # 10
        (-12.637, 1.9, None),
        (-7.73, 1.17, 1.883),
        (-19.123, 2.25, None),
        (-7.37, 1.5, 1.883),
        (-13.353, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5995299A/embodiment-5")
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
