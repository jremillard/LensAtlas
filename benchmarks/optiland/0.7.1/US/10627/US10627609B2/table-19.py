"""Zoom lens, 22 elements, 28.8545 to 131.0533 mm, f/3.8576 to 6.4925. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d30, d35
    1: (0.5, 17.9058, 5.3449, 3.3909, 14.4999),
    2: (19.3649, 8.5564, 2.5759, 10.9158, 22.013),
    3: (39.7906, 0.5, 2.2903, 17.2018, 33.9574),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.71157e-06, 1.18861e-09, 3.38388e-11, -1.90861e-13, 5.36068e-16),
    14: (0.0, -1.11777e-06, 2.27991e-09, -1.08008e-10, 7.44692e-13, 0.0),
    28: (0.0, -4.53672e-08, 5.06353e-08, -4.93036e-11, 2.48692e-12, 0.0),
    33: (0.0, 2.07822e-05, 2.11072e-08, 1.16418e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d30, d35):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (84.3024, 0.8, 1.84666),  # 1
        (62.5926, 6.3443, 1.497),
        (330.356, 0.2, None),
        (65.7334, 5.5734, 1.497),
        (447.8758, d5, None),  # 5
        (54.3719, 0.3, 1.5146),
        (53.4223, 1.0, 1.72916),
        (15.456, 6.287, None),
        (-63.4884, 0.8, 1.61997),
        (17.5172, 4.5555, 1.90366),  # 10
        (187.6994, 4.386, None),
        (-21.4704, 0.8, 1.7725),
        (-37.2438, 0.2, 1.5146),
        (-37.2438, d14, None),
        (INF, 1.0, None),  # 15
        (31.3646, 0.8, 2.001),
        (17.7346, 5.6769, 1.497),
        (-15.2319, 0.8, 1.72916),
        (-46.0205, 0.2, None),
        (30.1538, 2.9113, 1.84666),  # 20
        (77.3404, d21, None),
        (105.4421, 4.5488, 1.59282),
        (-23.1616, 0.8, 2.001),
        (-32.5942, 0.4025, None),
        (31.9391, 1.0046, 1.95375),  # 25
        (13.0143, 6.8272, 1.59551),
        (-125.7029, 5.488, None),
        (912.0688, 0.2, 1.5146),
        (593.4635, 0.8, 1.48749),
        (22.5973, d30, None),  # 30
        (103.3691, 3.8554, 1.51742),
        (-48.9646, 9.986, None),
        (-19.1601, 0.2, 1.5146),
        (-20.9168, 1.0, 1.72916),
        (-45.4656, d35, None),  # 35
        (INF, 2.5, 1.5168),
        (INF, 1.0, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10627609B2/table-19")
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
