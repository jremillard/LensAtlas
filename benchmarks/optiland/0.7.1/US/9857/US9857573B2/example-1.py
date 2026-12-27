"""US9857573B2/example-1: telephoto lens, 21 elements, 102.873 mm, f/4.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 102.873 / 4.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (269.48203, 2.22, (1.83481, 42.72)),  # 1
    (107.65, 8.45, (1.497, 81.54)),
    (-666.67333, 0.15, None),
    (96.62397, 7.95, (1.43875, 94.66)),
    (INF, 47.912, None),  # 5
    (-208.6923, 3.69, (1.60562, 43.71)),
    (-38.623, 1.0, (1.755, 52.32)),
    (-78.9165, 2.3, None),
    (-167.21335, 1.01, (1.59522, 67.73)),
    (25.005, 3.09, (1.7847, 26.29)),  # 10
    (44.82826, 2.87, None),
    (-69.05525, 1.0, (1.816, 46.62)),
    (193.37055, 28.893, None),
    (71.43178, 5.72, (1.58913, 61.13)),
    (-44.45211, 0.15, None),  # 15
    (39.58695, 6.53, (1.497, 81.54)),
    (-33.114, 1.0, (1.90043, 37.37)),
    (139.34617, 0.18, None),
    (28.837, 6.7, (1.58267, 46.42)),
    (-28.837, 1.0, (1.51742, 52.43)),  # 20
    (21.27628, 2.78, None),
    (INF, 11.359, None),  # 22: stop
    (49.78064, 4.67, (1.497, 81.54)),
    (-56.44194, 0.33, None),
    (-40.48697, 1.0, (1.83481, 42.72)),  # 25
    (-448.89591, 0.17, None),
    (40.52272, 1.01, (1.697, 48.52)),
    (20.75, 4.3, (1.51742, 52.43)),
    (-43.73001, 7.202, None),
    (92.4472, 1.0, (1.618, 63.33)),  # 30
    (16.39421, 2.63, None),
    (INF, 1.01, (1.497, 81.54)),
    (14.909, 4.45, (1.6935, 53.2)),
    (53.2203, 5.165, None),
    (-249.66626, 2.91, (1.54072, 47.23)),  # 35
    (-49.77001, 36.048, None),
    (INF, 2.15, (1.54763, 54.99)),
    (INF, 0.7, (1.49784, 54.95)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9857573B2/example-1")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
