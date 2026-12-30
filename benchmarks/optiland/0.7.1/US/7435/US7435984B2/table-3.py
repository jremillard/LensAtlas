"""Alignment microscope for an exposure machine, 27x, comparison example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.82  # um
STOP = 1  # not given in the patent
EPD = 0.62  # no value depends on it
DISTANCE = 97.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 63.35, 1.509926),  # 1
    (INF, 50.0, None),
    (INF, 5.0, 1.595359),
    (30.0015, 6.0, None),
    (37.6822, 6.0, 1.492247),  # 5
    (-77.6918, 213.0, None),
    (INF, 14.9987, None),
    (INF, 32.1309, None),
    (80.7154, 7.0, 1.509926),
    (50.6051, 5.0, None),  # 10
    (-65.4325, 6.0, 1.492247),
    (-41.2342, 5.0, None),
    (488.9258, 6.0, 1.595389),
    (INF, 167.0314, None),
    (INF, 168.6186, None),  # 15
    (INF, 5.0, 1.509926),
    (INF, 50.0, None),
    (INF, 10.0, 1.509926),
    (INF, 100.0, None),
    (INF, 10.0, 1.509926),  # 20
    (INF, 173.5, None),
    (INF, 61.4669, None),
    (INF, 24.1926, None),
    (65.5, 6.0, 1.760624),
    (-65.5, 1.0, None),  # 25
    (32.58, 4.0, 1.783239),
    (-47.79, 1.0, None),
    (-25.0, 5.0, 1.760624),
    (-107.5394, 50.2248, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7435984B2/table-3")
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
