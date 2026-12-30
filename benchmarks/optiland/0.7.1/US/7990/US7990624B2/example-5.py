"""Zoom lens, 13 elements, 5.13 to 99.93 mm, f/2.87 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d14, d23, d25, d29
    1: (0.7, 26.37, 7.79, 4.48, 6.5, 1.001499),
    2: (21.82, 8.79, 3.75, 3.06, 13.81, 0.996825),
    3: (41.22, 1.95, 1.1, 29.25, 4.37, 0.990761),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.049432, -9.60062e-05, 2.70978e-07, -6.8618e-08, 2.12024e-09),
    24: (-1.85504, 2.44173e-05, 3.02251e-07, -3.36277e-09, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d23, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (76.193, 1.8, 1.8061),  # 1
        (37.01, 6.3, 1.497),
        (-702.777, 0.2, None),
        (35.961, 4.25, 1.60311),
        (156.906, d5, None),  # 5
        (50.721, 1.0, 1.883),
        (10.92, 2.1, None),
        (35.606, 0.8, 1.883),
        (9.387, 3.6, None),
        (-36.86, 0.7, 1.8061),  # 10
        (52.442, 0.2, None),
        (18.975, 2.4, 1.92286),
        (-151.791, d13, None),
        (INF, d14, None),
        (11.623, 3.2, 1.58313),  # 15
        (-83.577, 4.3, None),
        (25.898, 0.8, 1.92286),
        (10.684, 0.5, None),
        (26.374, 2.0, 1.7725),
        (-33.636, 0.4, None),  # 20
        (131.126, 0.7, 1.60311),
        (33.819, 0.3, None),
        (INF, d23, None),
        (20.173, 2.0, 1.58313),
        (143.976, d25, None),  # 25
        (-44.207, 1.8, 1.51633),
        (-25.803, 1.51, None),
        (INF, 1.0, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7990624B2/example-5")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
print(json.dumps(out))
