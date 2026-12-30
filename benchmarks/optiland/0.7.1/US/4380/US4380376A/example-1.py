"""Zoom lens, 13 elements, 36 to 103 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d24
    1: (0.007, 32.809, 52.572274),
    2: (15.007, 16.292, 58.089683),
    3: (33.007, 1.082, 50.301968),
}


def rows(d6, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (262.97106, 2.5, 1.80518),  # 1
        (77.86633, 0.82, None),
        (81.68581, 8.15, 1.62041),
        (-233.25481, 0.15, None),
        (50.93572, 4.21, 1.6516),  # 5
        (168.84094, d6, None),
        (410.3958, 1.0, 1.7859),
        (33.49766, 2.5, None),
        (165.71959, 2.48, 1.80518),
        (-58.57077, 0.7, 1.7859),  # 10
        (23.56871, 4.36, None),
        (27.80333, 2.32, 1.80518),
        (53.31014, d13, None),
        (40.56176, 4.0, 1.62041),
        (530.29479, 0.15, None),  # 15
        (33.64676, 4.43, 1.62041),
        (165.70311, 5.69, None),
        (-52.11176, 4.09, 1.6668),
        (29.61205, 3.91, None),
        (164.83944, 3.41, 1.62299),  # 20
        (-33.92492, 1.17, None),
        (150.08264, 1.2, 1.60342),
        (31.49986, 5.78, 1.6968),
        (-412.30446, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4380376A/example-1")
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
