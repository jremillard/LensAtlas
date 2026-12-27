"""US10241306B2/example-5: telephoto lens, 18 elements, 440.935 mm, f/4.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 440.935 / 4.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (215.266, 11.5, (1.48749, 70.23)),  # 1
    (1535.372, 37.578, None),
    (88.716, 14.158, (1.43875, 94.66)),
    (424.474, 37.426, None),
    (203.983, 3.546, (1.755, 52.32)),  # 5
    (54.116, 12.142, (1.43875, 94.66)),
    (324.512, 4.778, None),
    (97.727, 9.879, (1.43875, 94.66)),
    (-150.126, 2.8, (1.6968, 55.53)),
    (150.668, 70.467, None),  # 10
    (78.749, 6.236, (1.57099, 50.8)),
    (-91.0, 2.0, (1.883, 40.76)),
    (-259.795, 3.901, None),
    (INF, 20.308, None),  # 14: stop
    (657.445, 2.079, (1.8081, 22.76)),  # 15
    (-100.323, 0.792, (1.713, 53.87)),
    (30.352, 23.879, None),
    (33.984, 5.346, (1.43875, 94.66)),
    (-92.054, 3.871, None),
    (369.045, 2.426, (1.92286, 20.88)),  # 20
    (-53.903, 0.891, (1.618, 63.4)),
    (23.158, 3.881, None),
    (-36.33, 0.891, (1.6968, 55.53)),
    (46.784, 3.277, None),
    (44.502, 7.96, (1.65412, 39.68)),  # 25
    (-27.295, 1.782, (1.92286, 20.88)),
    (-57.477, 0.297, None),
    (52.024, 8.544, (1.56732, 42.82)),
    (-26.618, 2.277, (1.92286, 20.88)),
    (-51.051, 34.262957, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241306B2/example-5")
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
