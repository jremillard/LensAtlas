"""Zoom lens, 12 elements, 28.9 to 78.01 mm, f/4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (3.5, 10.91, 8.538358),
    2: (9.89, 5.47, 26.144641),
    3: (16.38, 2.3, 46.243948),
}


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-67.0, 1.5, 1.834),  # 1
        (30.0, 3.51, None),
        (36.202, 7.08, 1.58913),
        (-33.947, 0.1, None),
        (43.636, 3.04, 1.51633),  # 5
        (-556.668, d6, None),
        (-24.946, 1.2, 1.83481),
        (14.033, 3.98, 1.80518),
        (-52.172, 0.6, None),
        (-26.069, 1.5, 1.80518),  # 10
        (-39.868, 3.49, None),
        (27.017, 6.7, 1.48749),
        (-9.836, 1.35, 1.80518),
        (-17.942, 0.1, None),
        (1486.734, 2.0, 1.6968),  # 15
        (-31.968, d16, None),
        (-23.032, 2.6, 1.80518),
        (-16.225, 2.66, None),
        (-19.823, 1.4, 1.834),
        (-33.986, 3.84, None),  # 20
        (-12.163, 1.4, 1.804),
        (-52.931, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5033832A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
