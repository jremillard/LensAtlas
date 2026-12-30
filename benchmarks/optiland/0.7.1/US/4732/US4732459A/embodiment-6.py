"""Telephoto lens, 11 elements, 400 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d13, d22
    1: (INF, 102.683, 25.175, 113.884459),
    2: (3643.49415, 122.483, 5.375, 113.51657),
}


def rows(d8, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (404.62, 12.4, 1.49782),  # 1
        (-739.128, 0.5, None),
        (229.061, 19.0, 1.49782),
        (-576.364, 6.5, None),
        (-504.589, 5.7, 1.7495),  # 5
        (450.293, 1.6, None),
        (174.251, 14.3, 1.49782),
        (610.132, d8, None),
        (774.302, 7.5, 1.79504),
        (-170.747, 3.4, 1.51454),  # 10
        (112.007, 11.2, None),
        (-135.143, 4.5, 1.4645),
        (98.477, d13, None),
        (537.096, 1.5, 1.67163),
        (109.866, 9.7, 1.59319),  # 15
        (-106.723, 26.0, None),
        (INF, 2.0, 1.5168),
        (INF, 7.8, None),
        (-180.104, 2.9, 1.79631),
        (-975.725, 1.0, None),  # 20
        (119.226, 5.8, 1.53172),
        (3284.36, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4732459A/embodiment-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
