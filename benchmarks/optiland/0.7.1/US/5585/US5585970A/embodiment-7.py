"""Zoom lens, 13 elements, 24.7 to 116.998 mm, f/3.81 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d23
    1: (47.9962, 0.8807, 19.6307, 37.934383),
    2: (17.2434, 8.3246, 11.4171, 56.413863),
    3: (0.882, 27.0244, 0.9108, 93.569936),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -8.887e-06, -6.719e-09, 1.4e-12, -1.32e-14),
    21: (0.0, 1.593e-05, 1.829e-08, -1.448e-11, 1.429e-13),
}  # fmt: skip


def rows(d5, d13, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-201.6716, 1.7, 1.744),  # 1
        (26.9346, 4.8095, None),
        (50.6776, 6.5, 1.80518),
        (-208.1603, 1.5, 1.62041),
        (39.5855, d5, None),  # 5
        (38.8378, 1.0, 1.80518),
        (26.9488, 5.4843, 1.48749),
        (-319.9544, 0.1, None),
        (41.017, 6.6185, 1.48749),
        (-37.0346, 1.0, 1.8306),  # 10
        (-133.8048, 0.1, None),
        (42.6802, 3.8492, 1.62041),
        (-375.5904, d13, None),
        (INF, 1.5, None),
        (-107.5493, 3.027, 1.7552),  # 15
        (-25.665, 1.0, 1.51454),
        (56.8089, 1.6638, None),
        (-60.2616, 1.0, 1.744),
        (417.0931, d19, None),
        (50.0836, 4.23, 1.48749),  # 20
        (-35.444, 0.8, None),
        (-30.7404, 1.0, 1.80518),
        (-52.3046, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5585970A/embodiment-7")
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
