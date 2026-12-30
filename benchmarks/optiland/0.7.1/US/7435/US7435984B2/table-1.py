"""Alignment microscope for an exposure machine in vacuum, 27x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.82  # um
STOP = 5
EPD = 0.48  # no value depends on it
DISTANCE = 97.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 63.35, 1.509926),  # 1
    (INF, 50.0, None),
    (INF, 5.5, 1.689068),
    (-132.1073, 191.6043, None),
    (INF, 38.3957, None),  # 5
    (107.17, 5.0, 1.629724),
    (-69.3428, 2.1, None),
    (-29.3717, 3.0, 1.481913),
    (54.9626, 3.3, None),
    (127.758, 5.0, 1.731674),  # 10
    (-31.1992, 3.0, None),
    (-38.0253, 1.5, 1.509897),
    (101.8728, 4.5, None),
    (INF, 5.0, 1.509926),
    (INF, 3.0, None),  # 15
    (INF, 10.0, 1.509926),
    (INF, 337.2491, None),
    (INF, 13.9081, None),
    (INF, 4.0, 1.731674),
    (-24.5481, 1.7, None),  # 20
    (50.7748, 2.5, 1.481913),
    (48.7204, 5.0, None),
    (16.5623, 5.0, 1.481913),
    (-889.4372, 7.0, None),
    (INF, 264.6794, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7435984B2/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
