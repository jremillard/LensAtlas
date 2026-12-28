"""US4457596A/embodiment-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.974, 5.725, (1.713, 54)),  # 1: stop
    (46.733, 0.5725, None),
    (38.655, 5.1525, (1.77279, 49.4)),
    (72.381, 2.4331, None),
    (-264.361, 2.5762, (1.68893, 31.1)),  # 5
    (28.17, 4.2937, None),
    (83.665, 8.5875, (1.77279, 49.4)),
    (-31.587, 2.29, (1.62041, 60.4)),
    (-192.429, 76.3, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4457596A/embodiment-1")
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
