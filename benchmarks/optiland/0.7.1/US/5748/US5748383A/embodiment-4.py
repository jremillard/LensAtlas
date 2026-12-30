"""Zoom lens, 13 elements, 30.895 to 147.828 mm, f/4.25 to 11.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d13, d18, d24
    1: (0.6059, 6.9291, 3.5723, 18.4427, 7.67378),
    2: (10.4855, 4.5354, 2.8976, 10.137, 28.63707),
    3: (26.1501, 1.8177, 5.2106, 1.8177, 69.06404),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.7552, -3.58895e-05, -1.58119e-08, -2.36594e-09, 9.68023e-12),
}  # fmt: skip


def rows(d3, d10, d13, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (44.5313, 5.4529, 1.48749),  # 1
        (-48.9895, 1.3329, 1.84666),
        (-94.5796, d3, None),
        (25.0213, 0.9694, 1.6968),
        (11.816, 3.7959, None),  # 5
        (-50.3337, 1.3329, 1.835),
        (13.3518, 2.7871, 1.80518),
        (82.1339, 0.1212, None),
        (22.7845, 1.9388, 1.60342),
        (109.4243, d10, None),  # 10
        (-114.0073, 1.6965, 1.835),
        (-21.7264, 0.9694, None),
        (INF, d13, None),
        (-13.539, 0.9694, 1.8061),
        (19.3508, 3.0294, 1.5168),  # 15
        (-15.8192, 0.1212, None),
        (44.1555, 2.9082, 1.60738),
        (-16.9571, d18, None),
        (-68.1265, 3.2718, 1.76182),
        (-21.937, 0.4028, None),  # 20
        (-77.4049, 1.2118, 1.835),
        (302.933, 5.156, None),
        (-14.583, 1.4541, 1.835),
        (-134.763, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5748383A/embodiment-4")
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
