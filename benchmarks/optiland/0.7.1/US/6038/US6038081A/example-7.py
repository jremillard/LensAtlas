"""Video camera zoom lens, 11 elements, 4.28 to 49.42 mm, f/1.66 to 2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d19
    1: (0.6, 23.87, 7.41, 8.04, 1.998806),
    2: (13.83, 10.64, 3.4, 12.05, 1.997362),
    3: (21.65, 2.82, 4.18, 11.27, 1.996663),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (20.004, -5.2868e-06, -3.7567e-08, 2.9108e-10, -1.4457e-12, 1.3908e-15),
    3: (31.485, 6.2207e-06, -2.0316e-08, 3.5277e-10, -1.1523e-12, 1.6296e-15),
    8: (-0.6045, 0.00023197, 6.631e-06, -4.301e-06, 3.8867e-07, -1.2387e-08),
    10: (-0.066306, 2.6455e-05, -4.1223e-06, -1.5672e-07, 5.3345e-09, 0.0),
    11: (-0.10562, -0.0005405, 5.0631e-05, -2.5501e-06, 6.4928e-08, -6.5338e-10),
    12: (-0.24445, -0.00055591, 5.7184e-05, -2.7751e-06, 6.816e-08, -6.6765e-10),
    13: (-0.058141, -0.0001283, 1.9963e-05, -1.0075e-06, 2.245e-08, -1.9907e-10),
    15: (-4.1675, 0.00059356, 8.5282e-06, -9.7259e-07, 3.1741e-08, -3.8912e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (72.376, 2.0, 1.583),  # 1
        (18.465, 6.5, 1.497),
        (267.738, 0.2, None),
        (21.765, 4.2, 1.60311),
        (-1961.821, d5, None),  # 5
        (79.651, 0.55, 1.7725),
        (5.259, 3.05, None),
        (-8.246, 1.65, 1.497),
        (8.513, 2.6, 1.583),
        (-27.28, d10, None),  # 10
        (19.254, 2.5, 1.497),
        (-41.687, d12, None),
        (17.308, 3.4, 1.497),
        (-17.714, 2.1, 1.583),
        (9.933, 0.3, None),  # 15
        (10.888, 4.1, 1.58913),
        (-16.96, d17, None),
        (INF, 4.48, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038081A/example-7")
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
