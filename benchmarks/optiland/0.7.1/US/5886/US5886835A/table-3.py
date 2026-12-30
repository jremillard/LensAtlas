"""Relay lens at natural size, NA 0.32, for deep red light. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 1.02  # of the object

ROWS = [  # radius, thickness, index
    (INF, 12.7, 1.512802),  # 1
    (INF, 2.0, None),
    (3588.457, 5.0, 1.790843),
    (69.81578, 12.8, None),
    (-173.60419, 11.0, 1.74585),  # 5
    (-87.04525, 44.5, None),
    (-1934.1848, 19.0, 1.690665),
    (-88.92216, 0.2, None),
    (100.55292, 18.0, 1.690665),
    (-329.89164, 0.2, None),  # 10
    (57.58631, 16.0, 1.584386),
    (331.54986, 1.5, None),
    (1345.026, 4.0, 1.790843),
    (40.76241, 12.1, None),
    (INF, 12.1, None),  # 15
    (-40.76241, 4.0, 1.790843),
    (-1345.026, 1.5, None),
    (-331.54986, 16.0, 1.584386),
    (-57.58631, 0.2, None),
    (329.89164, 18.0, 1.690665),  # 20
    (-100.55292, 0.2, None),
    (88.92216, 19.0, 1.690665),
    (1934.1848, 44.5, None),
    (87.04525, 11.0, 1.74585),
    (173.60419, 12.8, None),  # 25
    (-69.81578, 5.0, 1.790843),
    (-3588.457, 2.0, None),
    (INF, 12.7, 1.512802),
    (INF, 1.02, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5886835A/table-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["total_length"] = None  # this program cannot calculate it
print(json.dumps(out))
