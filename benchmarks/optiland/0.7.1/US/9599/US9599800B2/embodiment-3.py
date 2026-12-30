"""Zoom lens, 12 elements, 4.37 to 189.5 mm, f/3.5 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d25
    1: (0.8, 30.38, 7.83, 2.87, 3.02, 6.59),
    2: (15.56, 9.66, 6.36, 4.32, 4.09, 13.27),
    3: (59.69, 1.4, 0.5, 11.17, 18.98, 4.66),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.278153, -7.82789e-05, -3.21157e-06, -4.64299e-08),
    14: (0.0, 0.000106827, -5.30889e-06, 0.0),
    17: (0.0, -3.62509e-05, -2.23194e-06, 0.0),
    18: (0.0, -2.85881e-05, -4.55892e-07, 0.0),
    20: (6.52233, 1.17143e-05, 0.0, 0.0),
    21: (-2.12791, 2.80929e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (102.915, 1.2, 1.834),  # 1
        (44.373, 4.79, 1.497),
        (-154.375, 0.05, None),
        (36.68, 3.05, 1.48749),
        (114.337, d5, None),  # 5
        (504.493, 0.6, 1.83481),
        (7.748, 4.4, None),
        (-20.295, 0.5, 1.804),
        (45.122, 0.05, None),
        (19.033, 1.93, 1.94595),  # 10
        (1544.942, d11, None),
        (INF, d12, None),
        (8.624, 2.75, 1.4971),
        (-37.409, 2.61, None),
        (26.608, 0.4, 1.8061),  # 15
        (8.842, 0.98, None),
        (16.417, 1.56, 1.4971),
        (-20.552, 1.6, None),
        (INF, d19, None),
        (-30.283, 0.7, 1.5316),  # 20
        (26.328, d21, None),
        (17.46, 2.9, 1.5316),
        (-21.988, 0.3, None),
        (-25.624, 0.7, 2.10205),
        (-33.598, d25, None),  # 25
        (INF, 1.0, 1.51633),
        (INF, 0.54, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9599800B2/embodiment-3")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))
