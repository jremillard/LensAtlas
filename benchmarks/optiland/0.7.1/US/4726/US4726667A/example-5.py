"""Zoom lens, 13 elements, 28.8 to 82 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d7, d12, d17, d22
    1: (43.46, 3.01, 16.42, 36.823431),
    2: (14.07, 8.39, 10.07, 51.302303),
    3: (1.98, 15.96, 4.32, 65.473476),
}


def rows(d7, d12, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (354.171, 3.31, 1.691),  # 1
        (-1766.39, 0.1, None),
        (148.147, 1.97, 1.83481),
        (31.834, 7.47, None),
        (-609.3, 1.94, 1.48749),  # 5
        (26.515, 5.93, 1.78472),
        (50.157, d7, None),
        (53.467, 4.05, 1.62041),
        (-97.436, 0.1, None),
        (34.177, 6.99, 1.72916),  # 10
        (-33.472, 1.77, 1.80518),
        (240.699, d12, None),
        (-54.206, 2.4, 1.7552),
        (-23.161, 1.4, 1.49782),
        (55.692, 0.87, None),  # 15
        (-259.29, 1.22, 1.79952),
        (92.351, d17, None),
        (133.429, 8.2, 1.55963),
        (-15.102, 1.52, 1.834),
        (-37.893, 0.1, None),  # 20
        (2077.73, 2.55, 1.834),
        (-102.532, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726667A/example-5")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
