"""Telephoto lens with attachment, 11 elements, 800 mm, f/10.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (224.62, 14.2, 1.43387),  # 1
    (-142.9, 12.48, None),
    (-117.79, 5.0, 1.7859),
    (-909.15, 0.5, None),
    (162.63, 12.2, 1.48749),  # 5
    (-231.47, 80.73, None),
    (34.23, 5.0, 1.58913),
    (31.03, 10.0, None),
    (147.8, 2.2, 1.76182),
    (399.96, 3.3, 1.713),  # 10
    (76.94, 141.51, None),
    (36.41, 1.0, 1.713),
    (18.69, 1.3, None),
    (34.68, 5.55, 1.5927),
    (-31.67, 1.82, None),  # 15
    (-28.63, 1.0, 1.7859),
    (81.63, 9.09, None),
    (115.07, 8.7, 1.50137),
    (-22.67, 0.15, None),
    (-58.78, 1.2, 1.72342),  # 20
    (173.41, 90.578279, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4253736A/embodiment-i-with-attachment")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
