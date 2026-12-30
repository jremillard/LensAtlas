"""Zoom lens, 12 elements, 71.7 to 204 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d21
    1: (2.676, 30.909, 16.247, 57.560068),
    2: (27.67, 19.949, 2.213, 57.560343),
    3: (42.488, 1.462, 5.882, 57.560215),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (165.681, 2.5, 1.76182),  # 1
        (69.33, 6.5, 1.58913),
        (-1038.455, 0.2, None),
        (84.754, 5.0, 1.58913),
        (INF, d5, None),  # 5
        (-312.4, 3.6, 1.84666),
        (-38.993, 1.5, 1.713),
        (51.61, 3.8, None),
        (-45.354, 1.5, 1.6968),
        (289.218, d10, None),  # 10
        (116.18, 6.1, 1.56883),
        (-29.903, 1.5, 1.7552),
        (-56.514, d13, None),
        (34.56, 6.0, 1.56883),
        (529.24, 7.22, None),  # 15
        (-116.18, 2.0, 1.80518),
        (170.977, 20.31, None),
        (137.015, 5.0, 1.58144),
        (-52.829, 9.48, None),
        (-25.22, 2.0, 1.713),  # 20
        (-50.5, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4629292A/embodiment-1")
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
