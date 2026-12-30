"""Camera lens, 12 elements, 60.07 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (INF, 1.0),
    2: (594.8, 3.453),
    3: (117.5, 13.198),
}


def rows(d10):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (105.511, 1.419, 1.8042),  # 1
        (22.989, 18.881, None),
        (37.877, 5.0, 1.83481),
        (-102.795, 15.545, None),
        (INF, 4.836, None),  # 5
        (-24.951, 1.29, 1.84666),
        (32.005, 8.397, 1.51742),
        (-25.195, 0.2, None),
        (87.854, 3.02, 1.90366),
        (-67.646, d10, None),  # 10
        (32.16, 3.769, 1.84666),
        (-85.718, 0.9, 1.80518),
        (24.613, 5.0, None),
        (80.0, 1.216, 1.83481),
        (23.022, 4.685, 1.58144),  # 15
        (-59.586, 2.415, None),
        (-120.001, 1.2, 1.7725),
        (120.001, 2.047, None),
        (-37.102, 1.2, 1.7725),
        (272.653, 0.5, None),  # 20
        (70.026, 3.5, 1.62041),
        (-70.026, 44.578, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7880797B2/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
