"""US4412726A/embodiment-1: fisheye lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.7745, 0.1299, (1.713, 53.93)),  # 1
    (0.8821, 0.5688, None),
    (1.6822, 0.0938, (1.618, 63.38)),
    (0.8064, 0.3313, None),
    (1.6265, 0.4838, (1.59551, 39.23)),  # 5
    (-0.7284, 0.0969, (1.6228, 56.98)),
    (8.3331, 0.05, None),
    (7.6334, 0.1875, (1.805, 40.97)),
    (INF, 0.0806, None),
    (INF, 0.0938, (1.581, 41)),  # 10
    (INF, 0.1, None),
    (INF, 0.1413, None),  # 12: stop
    (-2.8724, 0.05, (1.5927, 35.29)),
    (2.8034, 0.25, (1.6405, 60.08)),
    (-1.1513, 0.0063, None),  # 15
    (3.2583, 0.2919, (1.48749, 70.15)),
    (-0.8827, 0.0913, (1.80518, 25.43)),
    (-1.7116, 2.324, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4412726A/embodiment-1")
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
