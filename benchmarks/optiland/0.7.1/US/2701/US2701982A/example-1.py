"""US2701982A/example-1: camera lens, 8 elements, 100 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 1

ROWS = [  # radius, thickness, (index, Abbe number)
    (164.13, 10.99, (1.6751, 32.3)),  # 1
    (559.2, 0.23, None),
    (100.12, 11.45, (1.6689, 46.7)),
    (213.54, 0.23, None),
    (58.04, 22.95, (1.6913, 53.8)),  # 5
    (2551.1, 2.58, (1.6751, 32.3)),
    (32.39, 15.68, None),
    (INF, 14.98, None),  # 8: stop
    (-40.42, 2.74, (1.6992, 30.2)),
    (192.98, 27.92, (1.6204, 60.2)),  # 10
    (-55.53, 0.23, None),
    (192.98, 7.98, (1.6913, 53.8)),
    (-225.3, 0.23, None),
    (175.09, 8.48, (1.6913, 53.8)),
    (-203.55, 56.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2701982A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
