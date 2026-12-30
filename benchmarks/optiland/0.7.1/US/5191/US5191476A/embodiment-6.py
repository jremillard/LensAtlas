"""Zoom lens, 14 elements, 36.028 to 102 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d25
    1: (0.9353, 17.6849, 21.848, 38.95803),
    2: (12.749, 9.5974, 18.9487, 49.94555),
    3: (24.58, 2.3965, 17.9842, 58.11151),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.786e-06, -8.848e-09, 1.576e-11, -5.695e-15),
    24: (0.0, -4.387e-06, 1.674e-08, -6.617e-11, 1.724e-13),
}  # fmt: skip


def rows(d5, d14, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (97.026, 2.5, 1.86074),  # 1
        (56.167, 8.0, 1.5168),
        (856.519, 0.1, None),
        (47.298, 6.8, 1.60311),
        (256.673, d5, None),  # 5
        (-493.392, 2.0, 1.6968),
        (19.765, 6.5, None),
        (-73.976, 3.5, 1.69911),
        (-32.755, 2.0, None),
        (-22.259, 1.8, 1.79668),  # 10
        (-117.348, 0.1, None),
        (51.581, 8.0, 1.69911),
        (-25.391, 1.8, 1.84042),
        (270.537, d14, None),
        (96.752, 5.8, 1.4645),  # 15
        (-56.649, 0.2, None),
        (35.498, 12.0, 1.51823),
        (-31.779, 2.0, 1.86074),
        (-205.042, d19, None),
        (46.604, 6.5, 1.79631),  # 20
        (-64.806, 0.1, None),
        (54.365, 3.8, 1.51823),
        (-458.484, 2.6, None),
        (-39.139, 2.0, 1.90265),
        (60.351, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5191476A/embodiment-6")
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
