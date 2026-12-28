"""US4690517A/embodiment-1: wide-angle lens, 12 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (194.441, 27.481, (1.62041, 60.4)),  # 1
    (496.499, 0.491, None),
    (135.475, 6.87, (1.7847, 26.1)),
    (54.154, 19.629, None),
    (95.25, 5.889, (1.713, 54)),  # 5
    (50.692, 18.648, None),
    (375.014, 15.703, (1.7552, 27.6)),
    (-147.513, 6.379, (1.77279, 49.4)),
    (58.69, 24.536, (1.62588, 35.6)),
    (INF, 0.491, None),  # 10
    (161.67, 16.194, (1.6727, 32.2)),
    (-462.413, 7.852, None),
    (-441.788, 15.703, (1.58267, 46.5)),
    (-80.115, 2.2, None),
    (INF, 13.994, None),  # 15: stop
    (-112.362, 22.083, (1.77279, 49.4)),
    (-69.443, 5.398, (1.7847, 26.1)),
    (264.223, 4.034, None),
    (-389.78, 10.796, (1.62041, 60.4)),
    (-85.215, 0.491, None),  # 20
    (472.174, 13.74, (1.62041, 60.4)),
    (-153.303, 186.3, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4690517A/embodiment-1")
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
