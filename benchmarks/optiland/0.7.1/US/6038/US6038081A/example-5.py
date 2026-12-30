"""Video camera zoom lens, 11 elements, 4.59 to 52.92 mm, f/1.66 to 2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d19
    1: (0.55, 22.42, 8.2, 8.76, 2.006289),
    2: (12.86, 10.11, 3.62, 13.34, 2.00249),
    3: (20.15, 2.82, 5.06, 11.9, 1.9581),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    1: (16.916, 0.0, 1.4047e-07, -3.603e-08, 2.9934e-10, -2.4861e-12, -1.3571e-15),
    3: (31.43, 0.0, 1.527e-05, 5.1136e-09, 3.5733e-10, -2.2707e-12, 6.7092e-15),
    8: (-1.1265, 0.0, 0.00014461, -3.5132e-06, -4.4443e-06, 3.9089e-07, -1.0312e-08),
    10: (-0.011946, 0.0, 4.0145e-05, -3.9531e-06, -5.4974e-07, 2.2483e-08, 0.0),
    11: (-0.033504, 0.0, -0.00052446, 4.999e-05, -2.571e-06, 6.4834e-08, -6.3403e-10),
    12: (-0.2193, 6.4379e-06, -0.00052042, 5.5418e-05, -2.7553e-06, 6.7425e-08, -6.4419e-10),
    13: (0.059626, 0.0, -8.8851e-05, 1.8225e-05, -9.5154e-07, 2.1885e-08, -1.9748e-10),
    15: (-4.364, 0.0, 0.00053681, 8.8449e-06, -9.2724e-07, 2.9687e-08, -3.5342e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (57.398, 5.5, 1.5247),  # 1
        (-29.272, 1.5, 1.583),
        (98.352, 0.2, None),
        (20.901, 3.5, 1.62299),
        (-750.168, d5, None),  # 5
        (107.432, 0.55, 1.7725),
        (5.084, 2.75, None),
        (-7.591, 1.0, 1.497),
        (7.087, 2.3, 1.583),
        (-23.452, d10, None),  # 10
        (17.778, 2.55, 1.497),
        (-42.863, d12, None),
        (18.167, 3.2, 1.497),
        (-16.636, 1.5, 1.583),
        (10.696, 0.25, None),  # 15
        (11.448, 4.1, 1.58913),
        (-17.879, d17, None),
        (INF, 4.48, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038081A/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
