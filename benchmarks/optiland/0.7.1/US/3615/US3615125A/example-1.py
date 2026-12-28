"""US3615125A/example-1: zoom lens, 15 elements, 80 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 80 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (123.951, 5.0, (1.62041, 60.3)),  # 1
    (-381.17, 0.1, None),
    (135.63, 7.3, (1.61375, 56.3)),
    (-156, 2.0, (1.7552, 27.5)),
    (357.629, 1.33, None),  # 5
    (10000, 3.7, (1.68893, 31.1)),
    (-44.55, 1.0, (1.51728, 69.6)),
    (49.824, 4.4, None),
    (-45.25, 1.2, (1.62041, 60.3)),
    (149.585, 39.4, None),  # 10
    (121.5, 4.0, (1.62041, 60.3)),
    (-51.315, 1.0, (1.62004, 36.3)),
    (-148.009, 10.88, None),
    (80.803, 4.7, (1.54814, 45.9)),
    (-1347.294, 0.7, None),  # 15
    (32.6, 10.4, (1.53172, 48.9)),
    (-222.2, 2.8, (1.7847, 26.1)),
    (44.818, 3.0, None),
    (INF, 35.1, None),  # 19: stop
    (103.461, 3.8, (1.5168, 64.2)),  # 20
    (-63.36, 3.0, None),
    (-31.22, 1.5, (1.744, 44.9)),
    (40, 4.9, (1.69895, 30)),
    (INF, 0.1, None),
    (62.328, 4.0, (1.70154, 41.1)),  # 25
    (-2085.243, 40.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3615125A/example-1")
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
