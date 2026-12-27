"""US9857573B2/example-3: telephoto lens, 21 elements, 102.89 mm, f/4.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 102.89 / 4.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (262.40932, 2.22, (1.83481, 42.72)),  # 1
    (105.54031, 8.384, (1.497, 81.54)),
    (-733.03668, 0.15, None),
    (95.96727, 7.808, (1.43387, 95.18)),
    (-15644.45936, 48.275, None),  # 5
    (-228.28533, 3.522, (1.58267, 46.42)),
    (-38.72547, 0.9, (1.6968, 55.53)),
    (-85.18699, 2.301, None),
    (-172.24235, 0.91, (1.59522, 67.73)),
    (23.88538, 3.576, (1.7847, 26.29)),  # 10
    (46.63101, 2.72, None),
    (-78.62778, 0.9, (1.83481, 42.72)),
    (120.57303, 28.061, None),
    (62.51644, 5.042, (1.60311, 60.64)),
    (-44.95879, 0.15, None),  # 15
    (37.70765, 6.383, (1.497, 81.54)),
    (-32.17618, 0.8, (1.90043, 37.37)),
    (122.86192, 1.69, None),
    (28.87948, 6.26, (1.58267, 46.42)),
    (-26.63471, 0.8, (1.51742, 52.43)),  # 20
    (20.72606, 2.745, None),
    (INF, 11.932, None),  # 22: stop
    (50.07194, 2.519, (1.497, 81.54)),
    (-74.92532, 0.437, None),
    (-40.58758, 0.7, (1.72, 41.98)),  # 25
    (-885.62981, 0.174, None),
    (38.59955, 0.71, (1.72, 43.69)),
    (20.36324, 4.38, (1.51742, 52.43)),
    (-42.139, 6.601, None),
    (133.32611, 0.7, (1.618, 63.33)),  # 30
    (17.23714, 2.422, None),
    (207.21027, 0.71, (1.497, 81.54)),
    (14.95626, 3.161, (1.697, 48.52)),
    (49.34035, 5.219, None),
    (-251.94791, 2.5, (1.51742, 52.43)),  # 35
    (-51.99972, 38.604, None),
    (INF, 2.15, (1.54763, 54.99)),
    (INF, 0.7, (1.49784, 54.95)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9857573B2/example-3")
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
