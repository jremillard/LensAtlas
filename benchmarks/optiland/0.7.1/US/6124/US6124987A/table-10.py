"""Zoom lens, 5 elements, 6.45766 to 12.8878 mm, f/3.1 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (21.15047, 3.97118, 1.0, 0.930044),
    2: (10.68957, 3.97118, 2.50912, 0.928395),
    3: (3.59877, 3.97118, 4.55065, 0.924821),
    4: (21.15047, 3.82156, 1.14887, 0.930318),
    5: (10.68957, 3.7243, 2.75499, 0.928958),
    6: (3.59877, 3.56552, 4.95532, 0.925761),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.023356, 4.6127e-05, 1.32652e-07, -5.25054e-10, 4.27477e-12),
    6: (0.297869, -0.000609241, 3.11555e-05, -9.08983e-06, 5.29995e-07),
    7: (-0.493209, 0.00305335, 0.000484476, -9.19806e-05, 1.38207e-05),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (91.72368, 1.0, 1.8042),  # 1
        (9.19127, 2.973668, None),
        (12.47048, 2.155528, 1.84666),
        (19.0504, d4, None),
        (INF, 0.2, None),  # 5
        (4.57962, 4.758498, 1.67969),
        (-15.84793, 0.447248, None),
        (-14.67994, 1.0, 1.84666),
        (5.70119, d9, None),
        (9.01692, 2.116799, 1.694861),  # 10
        (55.70163, d11, None),
        (INF, 2.3, 1.516),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6124987A/table-10")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:4], first=1))
out["f_g2"] = focal_length(build(table[4:11], first=5))
out["f_e5"] = focal_length(build(table[9:11], first=10))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
