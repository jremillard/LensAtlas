"""Reducing lens with 4 mirrors and equal centers, 3.4 times, study. Optiland 0.7.1.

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
DISTANCE = 40.0  # of the object

ROWS = [  # radius, thickness, index
    (-40.0, 10.0, 1.5),  # 1
    (-30.0, 149.62, None),
    (-224.623, -149.62, "mirror"),
    (-75.0, -8.33, 1.5),
    (-40.0, -180.0, None),  # 5
    (80.0, -20.0, 1.5),
    (100.0, -400.0, None),
    (500.0, 400.0, "mirror"),
    (100.0, -400.0, "mirror"),
    (500.0, 295.0, "mirror"),  # 10
    (205.0, 5.0, 1.5),
    (120.0, 300.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4812028A/eighth-embodiment")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
