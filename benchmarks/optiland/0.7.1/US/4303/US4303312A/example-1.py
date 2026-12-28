"""US4303312A/example-1: camera lens, 15 elements, 72.15 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 72.15 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (89.123, 3.8, (1.80517, 25.43)),  # 1
    (53.858, 7.8, (1.5168, 64.17)),
    (199.522, 0.1, None),
    (81.163, 7.0, (1.52341, 51.49)),
    (-956.76, 1.2, None),  # 5
    (-446.7, 1.6, (1.691, 54.71)),
    (31.851, 5.5, None),
    (-125.885, 2.5, (1.691, 54.71)),
    (112.204, 1.4, None),
    (50.844, 4.8, (1.6727, 32.21)),  # 10
    (-260.6, 35.672, None),
    (-66.834, 1.8, (1.691, 54.71)),
    (51.958, 4.5, (1.68893, 31.18)),
    (3073, 17.054, None),
    (118.844, 5.2, (1.61272, 58.63)),  # 15
    (-93.056, 0.1, None),
    (78.861, 4.8, (1.55232, 63.46)),
    (-370.55, 0.1, None),
    (52.703, 6.8, (1.48749, 70.41)),
    (-98.572, 2.7, (1.80518, 25.43)),  # 20
    (118.844, 2.4, None),
    (INF, 25.6, None),  # 22: stop
    (39.809, 2.6, (1.54814, 45.75)),
    (35.737, 23.4, None),
    (84.744, 4.0, (1.54814, 45.75)),  # 25
    (-147.48, 3.7, None),
    (-35.479, 2.5, (1.61765, 55.14)),
    (-125.885, 49.18, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4303312A/example-1")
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
