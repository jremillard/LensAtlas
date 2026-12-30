"""Zoom lens, 23 elements, 15 to 45 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 30
EPD = 0.75  # no value depends on it

POSITIONS = {  # d16, d24, d29
    1: (2.0, 21.58, 14.68),
    2: (24.44, 11.69, 2.12),
    3: (31.42, 2.02, 4.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.07564e-06, -4.49925e-11, -2.37866e-17, 2.77096e-17, -4.33307e-21),
}  # fmt: skip


def rows(d16, d24, d29):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (94.01569, 3.0, 1.772499),  # 1
        (32.08149, 22.0, None),
        (-207.77558, 2.0, 1.603001),
        (100.67023, 7.21946, None),
        (817.07836, 2.0, 1.772499),  # 5
        (40.02651, 10.08909, 1.805181),
        (163.57064, 6.32372, None),
        (559.20079, 6.8039, 1.48749),
        (-101.40751, 7.90856, None),
        (-2809.53668, 2.0, 1.84666),  # 10
        (68.42954, 12.08338, 1.496999),
        (-88.62346, 0.2, None),
        (99.15962, 13.71608, 1.496999),
        (-63.00426, 0.4, None),
        (41.6943, 5.86717, 1.58913),  # 15
        (88.39957, d16, None),
        (144.26656, 1.2, 1.804),
        (24.26363, 4.83826, None),
        (-40.33718, 1.2, 1.48749),
        (61.79067, 1.5241, None),  # 20
        (40.37278, 4.34628, 1.84666),
        (-92.05632, 1.34578, None),
        (-36.54169, 1.2, 1.804),
        (138.88755, d24, None),
        (146.2777, 1.4, 1.90366),  # 25
        (28.9974, 4.29574, 1.58913),
        (-153.41661, 0.2, None),
        (53.39657, 3.72996, 1.772499),
        (-188.14663, d29, None),
        (INF, 2.00003, None),  # 30
        (74.44004, 4.61253, 1.496999),
        (-42.90942, 5.01874, None),
        (-41.63925, 2.70181, 1.92286),
        (-22.03116, 1.2, 1.90366),
        (-125.44382, 16.68035, None),  # 35
        (-127.3355, 2.16299, 1.48749),
        (-61.46557, 0.19875, None),
        (-803.84559, 3.50099, 1.48749),
        (-39.35742, 0.19419, None),
        (54.40168, 5.92777, 1.496999),  # 40
        (-27.56393, 1.2, 2.0033),
        (-1111.58535, 40.01, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8928992B2/embodiment-4")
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
