"""US4437734A/example-1: camera lens, 9 elements, 121.168 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 121.168 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (161.53, 1.5, (1.80518, 25.5)),  # 1
    (43.284, 10.0, (1.713, 53.9)),
    (-181.654, 0.2, None),
    (73.861, 5.5, (1.713, 53.9)),
    (-1704.595, 0.925, None),  # 5
    (-108.243, 4.7, (1.7847, 26.1)),
    (-34.631, 2.3, (1.6968, 55.6)),
    (49.671, 4.366, None),
    (INF, 32.042, None),  # 9: stop
    (26.35, 13.6, (1.713, 53.9)),  # 10
    (250, 2.9, (1.72342, 38)),
    (27.045, 25.7, None),
    (-15.884, 2.4, (1.7847, 26.1)),
    (-21.077, 0.1, None),
    (70.7, 4.7, (1.6228, 56.7)),  # 15
    (-123.414, 58.798, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4437734A/example-1")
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
