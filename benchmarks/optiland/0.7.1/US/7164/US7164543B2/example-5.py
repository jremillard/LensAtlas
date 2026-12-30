"""Zoom lens, 11 elements, 5.944 to 16.834 mm, f/2.81 to 5.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d19, d27
    1: (13.74447, 1.02696, 3.97486, 0.591543),
    2: (6.49447, 6.56876, 5.68306, 0.580422),
    3: (0.99447, 0.95876, 16.79306, 0.561821),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-2.9459, -0.00015542, -2.1659e-06, 2.6492e-08),
    9: (-0.9755, 6.4179e-06, -9.147e-07, 4.9033e-08),
}  # fmt: skip


def rows(d7, d15, d19, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (21.9689, 0.8, 1.883),  # 1
        (6.1015, 1.65, None),
        (INF, 7.5, 1.883),
        (INF, 0.3, None),
        (-25.0938, 0.8, 1.883),  # 5
        (42.396, 1.8, 1.82114),
        (-20.3866, d7, None),
        (INF, 0.0, None),
        (7.5092, 2.0, 1.58913),
        (-25.9681, 0.2, None),  # 10
        (12.7999, 2.0, 1.497),
        (-12.7999, 1.5, 1.62004),
        (5.2389, 1.0, None),
        (25.684, 1.2, 1.6779),
        (417.9839, d15, None),  # 15
        (10.6526, 1.3, 1.497),
        (28.1536, 0.2, None),
        (7.9033, 1.2, 1.80518),
        (6.3799, d19, None),
        (9.8324, 0.8, 1.6485),  # 20
        (6.4986, 0.8, None),
        (14.858, 1.9, 1.58913),
        (-18.3676, 0.3, None),
        (INF, 1.66, 1.54437),
        (INF, 0.4418, None),  # 25
        (INF, 0.5, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7164543B2/example-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
