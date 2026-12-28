"""US12050364B2/example-4: wide-angle lens, 9 elements, 3.21 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 3.21 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.986, 1.9, (2.001, 29.1)),  # 1
    (11.822, 12.43, None),
    (-30.002, 1.05, (1.90043, 37.4)),
    (22.685, 14.27, None),
    (-37.095, 5.04, (1.90366, 31.3)),  # 5
    (-20.209, 18.56, None),
    (INF, 16.9, (1.8515, 40.8)),
    (INF, 10.0, None),
    (INF, 1.26, None),  # 9: stop
    (16.261, 0.5, (1.90043, 37.4)),  # 10
    (8.175, 2.45, (1.6398, 34.5)),
    (33.379, 0.41, None),
    (INF, 8.54, (1.8515, 40.8)),
    (INF, 2.42, None),
    (64.655, 1.72, (1.48749, 70.2)),  # 15
    (-38.843, 5.0, None),
    (11.372, 2.91, (1.497, 81.6)),
    (-63.549, 0.6, None),
    (33.099, 0.75, (1.95375, 32.3)),
    (6.951, 4.8, (1.497, 81.6)),  # 20
    (-37.414, 13.21, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12050364B2/example-4")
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
