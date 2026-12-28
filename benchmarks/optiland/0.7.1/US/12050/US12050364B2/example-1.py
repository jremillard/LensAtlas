"""US12050364B2/example-1: wide-angle lens, 10 elements, 3.21 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 3.21 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.291, 1.9, (2.001, 29.1)),  # 1
    (11.855, 12.09, None),
    (-45.428, 1.05, (1.713, 53.9)),
    (15.009, 10.52, None),
    (-35.359, 0.85, (1.90043, 37.4)),  # 5
    (28.556, 1.35, None),
    (41.9, 3.9, (1.60342, 38)),
    (-15.226, 7.1, None),
    (INF, 11.37, (1.8515, 40.8)),
    (INF, 6.96, None),  # 10
    (INF, 1.74, None),  # 11: stop
    (-358.576, 0.5, (1.755, 52.3)),
    (10.047, 3.13, (1.5927, 35.3)),
    (-21.792, 0.5, None),
    (INF, 11.37, (1.8515, 40.8)),  # 15
    (INF, 0.5, None),
    (16.882, 2.5, (1.48749, 70.2)),
    (-143.856, 3.78, None),
    (15.011, 2.75, (1.497, 81.6)),
    (-44.314, 0.59, None),  # 20
    (39.517, 0.75, (2.00069, 25.5)),
    (7.122, 5.92, (1.497, 81.6)),
    (-38.109, 13.21, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12050364B2/example-1")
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
