"""Video camera zoom lens, 11 elements, 4.28 to 49.46 mm, f/1.66 to 2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d6, d11, d13, d18, d20
    1: (0.6, 23.87, 7.41, 8.04, 1.99869),
    2: (13.83, 10.64, 3.4, 12.04, 2.006023),
    3: (21.65, 2.82, 4.19, 11.25, 2.00119),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (9.2047, -2.9806e-06, -4.1682e-08, 2.7055e-10, -9.4589e-13, 7.4281e-17),
    4: (31.298, 5.9649e-06, -4.9693e-08, 4.4066e-10, -1.2991e-12, -2.1482e-15),
    9: (-0.6045, 0.00023197, 6.631e-06, -4.301e-06, 3.8867e-07, -1.2387e-08),
    11: (-0.066306, 2.6455e-05, -4.1223e-06, -1.5672e-07, 5.3345e-09, 0.0),
    12: (-0.10562, -0.0005405, 5.0631e-05, -2.5501e-06, 6.4928e-08, -6.5338e-10),
    13: (-0.24445, -0.00055591, 5.7184e-05, -2.7751e-06, 6.816e-08, -6.6765e-10),
    14: (-0.058141, -0.0001283, 1.9963e-05, -1.0075e-06, 2.245e-08, -1.9907e-10),
    16: (-4.1675, 0.00059356, 8.5282e-06, -9.7259e-07, 3.1741e-08, -3.8912e-10),
}  # fmt: skip


def rows(d6, d11, d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (56.524, 2.0, 1.583),  # 1
        (17.052, 0.3, None),
        (17.723, 6.5, 1.497),
        (173.283, 0.2, None),
        (21.766, 4.2, 1.60311),  # 5
        (-2009.441, d6, None),
        (79.651, 0.55, 1.7725),
        (5.259, 3.05, None),
        (-8.246, 1.65, 1.497),
        (8.513, 2.6, 1.583),  # 10
        (-27.28, d11, None),
        (19.254, 2.5, 1.497),
        (-41.687, d13, None),
        (17.308, 3.4, 1.497),
        (-17.714, 2.1, 1.583),  # 15
        (9.933, 0.3, None),
        (10.888, 4.1, 1.58913),
        (-16.96, d18, None),
        (INF, 4.48, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038081A/example-9")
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
