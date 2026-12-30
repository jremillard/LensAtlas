"""Zoom lens, 10 elements, 39.34207 to 154.3565 mm, f/4.93 to 12.38. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d13, d18
    1: (3.4232, 0.5, 14.49499, 8.38971),
    2: (12.58945, 0.5, 7.46666, 29.23621),
    3: (16.38676, 0.5, 3.29506, 71.59514),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.7229, 4.2016e-05, -6.4534e-10, 5.4085e-11, 5.8453e-11),
    14: (-10.9706, -8.7105e-05, 2.7106e-06, -1.6444e-08, 1.2744e-10),
}  # fmt: skip


def rows(d4, d12, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-44.565, 1.5, 1.84666),  # 1
        (-66.0577, 0.15, None),
        (24.1165, 3.8, 1.497),
        (-237.8975, d4, None),
        (-20.795, 1.45, 1.834),  # 5
        (11.1186, 3.55, 1.72825),
        (160.8286, 0.12, None),
        (19.6614, 3.6336, 1.80809),
        (15.0183, 3.0, 1.51742),
        (-64.0395, 0.15, None),  # 10
        (32.3241, 2.45, 1.51633),
        (-19.3761, d12, None),
        (INF, d13, None),
        (-18.9165, 0.15, 1.52288),
        (-26.9708, 2.3, 1.80809),  # 15
        (-17.9565, 3.2228, None),
        (-9.7, 1.6, 1.72916),
        (-59.2171, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433940B1/embodiment-8")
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
