"""First part of an alignment microscope, 2x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.82  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 97.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 63.35, 1.509926),  # 1
    (INF, 50.0, None),
    (243.76, 5.5, 1.731674),
    (-343.6939, 191.6043, None),
    (INF, 38.3957, None),  # 5
    (INF, 5.0, 1.731674),
    (-32.1509, 2.1, None),
    (-24.253, 3.0, 1.481913),
    (28.4, 3.3, None),
    (36.3941, 5.0, 1.731674),  # 10
    (-44.4537, 3.0, None),
    (-60.5452, 1.5, 1.72472),
    (63.36834, 4.5, None),
    (INF, 5.0, 1.509926),
    (INF, 3.0, None),  # 15
    (INF, 10.0, 1.509926),
    (INF, 0.0, None),
    (INF, 330.04, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7435984B2/table-2")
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
