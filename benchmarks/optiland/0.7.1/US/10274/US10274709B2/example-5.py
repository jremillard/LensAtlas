"""US10274709B2/example-5: camera lens, 13 elements, 118.992 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 118.992 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (78.82662, 5.027, (1.48749, 70.24)),  # 1
    (-1077.13764, 0.15, None),
    (42.44558, 6.639, (1.497, 81.54)),
    (-3289.30984, 1.5, (1.62588, 35.7)),
    (33.46589, 1.278, None),  # 5
    (45.83183, 4.074, (1.804, 46.58)),
    (230.75096, 2.5, None),
    (-364.60488, 1.5, (1.72916, 54.68)),
    (38.05748, 2.888, None),
    (-1344.0248, 1.51, (1.51742, 52.43)),  # 10
    (29.39772, 3.906, (1.80518, 25.42)),
    (72.94994, 23.134, None),
    (INF, 2.0, None),  # 13: stop
    (101.4981, 6.01, (1.59522, 67.73)),
    (-36.29705, 1.5, (1.8044, 39.59)),  # 15
    (-79.31653, 26.445, None),
    (-222081.53762, 5.875, (1.497, 81.54)),
    (-31.43658, 1.5, (1.72342, 37.95)),
    (-47.71266, 39.863, None),
    (-52.47865, 1.51, (1.618, 63.33)),  # 20
    (93.1142, 4.031, (1.801, 34.97)),
    (-854.66935, 28.954, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.076, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274709B2/example-5")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
