"""US10241306B2/example-2: telephoto lens, 18 elements, 392.007 mm, f/4.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 392.007 / 4.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (150.727, 10.5, (1.48749, 70.23)),  # 1
    (651.737, 15.541, None),
    (71.134, 16.724, (1.43875, 94.66)),
    (362.718, 26.42, None),
    (158.408, 3.2, (1.6968, 55.53)),  # 5
    (41.4, 14.5, (1.43875, 94.66)),
    (414.878, 1.116, None),
    (61.312, 11.5, (1.43875, 94.66)),
    (-114.766, 3.0, (1.7725, 49.6)),
    (72.164, 30.845, None),  # 10
    (89.837, 7.0, (1.60342, 38.03)),
    (-1077.583, 3.5, None),
    (INF, 20.4, None),  # 13: stop
    (379.994, 2.1, (1.8081, 22.76)),
    (-187.856, 0.8, (1.713, 53.87)),  # 15
    (31.756, 27.948, None),
    (29.444, 1.0, (1.92119, 23.96)),
    (23.133, 5.053, (1.48749, 70.23)),
    (-127.088, 3.6, None),
    (188.909, 3.0, (1.85478, 24.8)),  # 20
    (-42.257, 0.9, (1.6968, 55.53)),
    (20.229, 4.624, None),
    (-30.088, 0.9, (1.6968, 55.53)),
    (172.684, 3.3, None),
    (45.787, 6.751, (1.62004, 36.26)),  # 25
    (-30.959, 2.5, (1.92286, 20.88)),
    (-45.012, 0.1, None),
    (64.53, 7.523, (1.61293, 37)),
    (-27.877, 2.5, (1.92286, 20.88)),
    (-70.103, 31.644899, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241306B2/example-2")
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
