"""Zoom lens, 7 elements, 39 to 195.7 mm, f/4.5 to 12.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d9, d13
    1: (2.5, 4.5, 15.99, 9.312054),
    2: (14.45, 1.99, 6.2, 43.116254),
    3: (17.45, 1.0, 2.78, 84.411147),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 7.1252e-05, -1.4086e-07, 0.0),
    10: (0.0, 5.1542e-05, -7.3993e-07, 8.6383e-09),
    11: (0.0, -4.8855e-05, -3.3759e-07, 0.0),
}  # fmt: skip


def rows(d4, d6, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-35.287, 1.5, 1.84666),  # 1
        (-44.491, 0.1, None),
        (22.08, 3.0, 1.497),
        (323.124, d4, None),
        (-18.846, 1.0, 1.618),  # 5
        (36.62, d6, None),
        (17.807, 1.0, 1.84666),
        (14.088, 4.2, 1.58913),
        (-18.408, d9, None),
        (67.766, 3.0, 1.58547),  # 10
        (-63.481, 3.45, None),
        (-10.956, 1.5, 1.72916),
        (156.316, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6657792B2/embodiment-5")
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
