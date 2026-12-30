"""Zoom lens, 11 elements, 39.494 to 172.699 mm, f/4.6 to 12.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d21
    1: (2.85, 15.0807, 7.99),
    2: (14.6991, 2.6175, 90.406),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-5.22698642, -7.17163390182e-05, 2.139840061343e-07, -5.317682219928e-10),
    17: (-36.42734403, -5.931983186656e-05, 4.447741348046e-07, -2.032630439287e-09),
}  # fmt: skip


def rows(d6, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-32.54, 1.0, 1.835),  # 1
        (575.357, 0.1, None),
        (69.675, 4.0, 1.48749),
        (-29.058, 0.1, None),
        (27.11, 4.03, 1.497),  # 5
        (489.293, d6, None),
        (-21.337, 1.62, 1.835),
        (12.86, 3.5, 1.72825),
        (-37.709, 1.21, None),
        (INF, 0.5, None),  # 10
        (51.687, 6.6, 1.497),
        (-13.79, 1.04, 1.84666),
        (-27.089, 0.1, None),
        (-324.076, 2.28, 1.58913),
        (-19.458, 1.2, None),  # 15
        (INF, d16, None),
        (-40.438, 3.17, 1.81474),
        (-14.233, 1.0, 1.497),
        (53.721, 4.7, None),
        (-13.274, 1.2, 1.8042),  # 20
        (-41.077, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6061187A/embodiment-2")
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
print(json.dumps(out))
