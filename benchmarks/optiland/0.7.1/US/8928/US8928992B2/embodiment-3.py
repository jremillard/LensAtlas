"""Zoom lens, 23 elements, 14 to 32 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 30
EPD = 0.7  # no value depends on it

POSITIONS = {  # d17, d24, d29
    1: (1.6, 20.32, 9.66),
    2: (15.72, 13.4, 2.46),
    3: (24.91, 2.72, 3.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.97535e-06, -5.16188e-10, 1.4956e-13, 2.031e-18, -3.19604e-21),
    10: (0.0, 2.31269e-07, -5.03317e-10, 8.88759e-13, -1.17437e-15, 5.19762e-19),
}  # fmt: skip


def rows(d17, d24, d29):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (152.53568, 2.5, 1.804),  # 1
        (33.23387, 21.92204, None),
        (-294.65548, 1.8, 1.59349),
        (88.90575, 2.0, None),
        (114.88268, 1.8, 1.59349),  # 5
        (49.51362, 8.0, None),
        (59.30182, 5.18614, 1.717362),
        (104.81202, 5.0, None),
        (445.83966, 7.89573, 1.48749),
        (-80.41913, 4.41178, None),  # 10
        (64.95869, 1.8, 1.85478),
        (34.95003, 11.85352, 1.43875),
        (746.9318, 0.2, None),
        (83.43049, 5.15893, 1.496999),
        (572.40587, 0.4, None),  # 15
        (59.12257, 8.94584, 1.58913),
        (-107.93626, d17, None),
        (-128.13466, 1.2, 1.59349),
        (18.65497, 5.50351, None),
        (-35.09497, 1.2, 1.43875),  # 20
        (167.08316, 0.5, None),
        (37.48125, 1.2, 1.43875),
        (27.45145, 2.4, 1.805181),
        (53.79181, d24, None),
        (206.54541, 1.4, 1.834),  # 25
        (26.07217, 4.84231, 1.51633),
        (-112.73214, 0.2, None),
        (41.61518, 3.0962, 1.772499),
        (-1425.61456, d29, None),
        (INF, 2.25353, None),  # 30
        (-97.13531, 6.41148, 1.496999),
        (-30.58323, 2.41245, None),
        (-35.46062, 3.6541, 1.808095),
        (-20.24968, 1.2, 1.882997),
        (-46.75387, 20.01291, None),  # 35
        (769.20614, 6.71955, 1.48749),
        (-65.69017, 0.19753, None),
        (76.59302, 7.26118, 1.48749),
        (-26.59813, 1.2, 1.805181),
        (109.64248, 0.16378, None),  # 40
        (45.90833, 6.18671, 1.51633),
        (-71.57209, 39.77, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8928992B2/embodiment-3")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
