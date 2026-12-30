"""Zoom lens, 7 elements, 38 to 76 mm, f/3.5 to 7. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11, d13
    1: (12.468, 1.087, 7.919647),
    2: (6.01, 19.965, 7.90729),
    3: (1.444, 46.622, 7.908182),
}


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.124, 2.15, 1.788),  # 1
        (44.214, 0.66, None),
        (-54.337, 0.8, 1.64328),
        (12.657, 5.04, None),
        (34.314, 0.75, 1.84666),  # 5
        (18.546, 2.7, 1.741),
        (-25.026, d7, None),
        (-58.524, 3.85, 1.58144),
        (-16.432, 2.13, None),
        (-14.162, 1.27, 1.7725),  # 10
        (151.442, d11, None),
        (326.512, 6.68, 1.62041),
        (-52.396, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4781447A/example-10")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
