"""US12517332B2/example-1: wide-angle lens, 18 elements, -5.2 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = -5.2 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.827, 1.2, (2.00069, 25.5)),  # 1
    (6.712, 4.39, None),
    (18.337, 1.0, (1.8081, 22.8)),
    (7.051, 4.66, None),
    (-7.891, 1.0, (1.59522, 67.7)),  # 5
    (13.103, 1.2, None),
    (32.327, 3.48, (2.001, 29.1)),
    (-15.953, 0.2, None),
    (INF, 12.0, (1.883, 40.8)),
    (INF, 0.5, None),  # 10
    (INF, 0.5, None),  # 11: stop
    (40.114, 1.0, (1.738, 32.3)),
    (13.261, 3.75, (1.59522, 67.7)),
    (-13.765, 12.54, None),
    (10.566, 6.92, (1.59522, 67.7)),  # 15
    (-21.744, 0.34, None),
    (-19.126, 1.2, (1.85478, 24.8)),
    (9.629, 1.24, None),
    (18.202, 6.18, (2.001, 29.1)),
    (-18.793, 1.34, None),  # 20
    (-9.726, 0.8, (1.738, 32.3)),
    (-26.088, 0.96, None),
    (43.841, 8.66, (1.72916, 54.7)),
    (-20.507, 23.06, None),
    (-206.735, 3.67, (2.00069, 25.5)),  # 25
    (-32.407, 2.23, None),
    (18.439, 4.18, (1.43875, 94.7)),
    (-19.222, 1.0, (1.66565, 35.6)),
    (-1197.331, 11.87, None),
    (95.703, 1.0, (2.001, 29.1)),  # 30
    (14.354, 3.65, (1.43875, 94.7)),
    (-26.746, 0.2, None),
    (27.807, 2.67, (1.48749, 70.2)),
    (-292.388, 0.2, None),
    (19.161, 3.72, (1.48749, 70.2)),  # 35
    (63.905, 28.4, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12517332B2/example-1")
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
