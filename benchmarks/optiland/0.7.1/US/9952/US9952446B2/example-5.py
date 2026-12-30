"""Zoom lens, 14 elements, 17.66 to 135.81 mm, f/1.85 to 3.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.88  # no value depends on it

POSITIONS = {  # d7, d12, d20, d23
    1: (3.91, 16.03, 3.79, 4.76),
    2: (13.52, 6.42, 7.18, 1.38),
    3: (18.47, 1.47, 0.98, 7.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-0.323085, -7.60166e-05, 2.46678e-07, -4.90244e-10),
    15: (-0.956626, 9.23051e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d20, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (39.003, 5.25, 1.497),  # 1
        (2003.993, 0.15, None),
        (29.6, 5.06, 1.497),
        (133.97, 7.32, None),
        (26.212, 4.32, 1.48749),  # 5
        (-145.479, 1.0, 1.90366),
        (29.218, d7, None),
        (25.86, 0.6, 2.001),
        (7.797, 3.39, None),
        (-8.273, 0.5, 1.6968),  # 10
        (14.965, 1.17, 1.95906),
        (-74.06, d12, None),
        (INF, 1.5, None),
        (11.195, 5.08, 1.58313),
        (-26.126, 1.26, None),  # 15
        (18.549, 0.6, 2.00069),
        (8.162, 4.2, 1.48749),
        (105.025, 0.14, None),
        (29.533, 2.19, 1.48749),
        (-22.733, d20, None),  # 20
        (97.689, 1.6, 1.95906),
        (-13.404, 0.5, 2.001),
        (11.21, d23, None),
        (10.88, 1.69, 1.60342),
        (304.611, 2.02, None),  # 25
        (INF, 2.34, 1.51633),
        (INF, 3.31, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9952446B2/example-5")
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
