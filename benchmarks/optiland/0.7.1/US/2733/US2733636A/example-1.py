"""US2733636A/example-1: camera lens, 6 elements, 100 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.446, 4.31, (1.6676, 41.9)),  # 1
    (103.469, 0.19, None),
    (30, 9.11, (1.7015, 41.1)),
    (113.169, 0.04, None),
    (113.169, 3.45, (1.7552, 27.5)),  # 5
    (19.185, 11.11, None),
    (INF, 10.015, None),  # 7: stop
    (-21.448, 2.16, (1.6034, 38)),
    (-28.951, 0.04, None),
    (-127.341, 9.16, (1.6935, 53.5)),  # 10
    (-21.276, 3.02, (1.5836, 42)),
    (-37.124, 70.08, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2733636A/example-1")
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
