"""Zoom lens, 7 elements, 36 to 68 mm, f/3.6 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (11.335, 10.193859),
    2: (6.659, 24.013212),
    3: (3.46, 41.904988),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 4.3505483e-05, -6.3119745e-08, 9.2651621e-09),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (24.849, 1.678, 1.58547),  # 1
        (29.005, 1.952, None),
        (-23.443, 6.004, 1.80518),
        (-32.772, 4.094, None),
        (38.31, 4.281, 1.58875),  # 5
        (-10.217, 1.581, 1.80518),
        (-17.178, d7, None),
        (-56.398, 3.034, 1.80518),
        (-17.807, 2.216, None),
        (-14.509, 1.35, 1.834),  # 10
        (-70.942, 2.329, None),
        (-17.954, 1.4, 1.834),
        (-52.327, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906077A/example-2")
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
