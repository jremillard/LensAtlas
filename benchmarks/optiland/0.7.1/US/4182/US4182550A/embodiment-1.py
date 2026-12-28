"""US4182550A/embodiment-1: camera lens, 7 elements, 100 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (88.05, 11.0, (1.7885, 45.7)),  # 1
    (404.87, 0.44, None),
    (51.06, 10.0, (1.7856, 42.8)),
    (80.1, 3.7, None),
    (99.43, 3.6, (1.7174, 29.4)),  # 5
    (33.09, 16.0, None),
    (INF, 16.13, None),  # 7: stop
    (-35.98, 3.5, (1.7618, 26.6)),
    (519.44, 16.7, (1.7885, 45.7)),
    (-59.97, 0.3, None),  # 10
    (-335.5, 10.4, (1.7885, 45.7)),
    (-71.84, 0.31, None),
    (208.23, 5.5, (1.7495, 50.1)),
    (-513.55, 71.9, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4182550A/embodiment-1")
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
