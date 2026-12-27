"""US9541743B2/example-18: telephoto lens, 15 elements, 10 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 10 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (183.0727, 0.809, (1.84666, 23.78)),  # 1
    (18.4457, 3.387, (1.72047, 34.71)),
    (-80.5449, 0.062, None),
    (22.4937, 1.805, (1.7725, 49.6)),
    (254.0232, 1.24, None),  # 5
    (82.1705, 0.558, (1.618, 63.33)),
    (9.7437, 2.12, None),
    (-22.3435, 0.499, (1.53715, 74.81)),
    (10.0824, 1.446, (1.72047, 34.71)),
    (33.8623, 10.447, None),  # 10
    (INF, 1.861, None),  # 11: stop
    (-9.483, 0.62, (1.8061, 40.92)),
    (25.7302, 0.04, None),
    (28.3996, 2.196, (1.51742, 52.43)),
    (-17.3443, 3.46, None),  # 15
    (58.8269, 2.19, (1.80518, 25.42)),
    (-34.721, 8.253, None),
    (15.1705, 2.951, (1.53715, 74.81)),
    (-128.7052, 4.322, None),
    (-77.7489, 0.623, (1.8061, 40.92)),  # 20
    (10.817, 3.074, (1.497, 81.54)),
    (-18.6816, 0.062, None),
    (53.9367, 1.228, (1.58913, 61.14)),
    (-56.9792, 0.75, None),
    (-16.2349, 0.543, (1.80518, 25.42)),  # 25
    (-28.5157, 1.319, None),
    (20.977, 1.501, (1.62041, 60.29)),
    (-4723.6871, 5.593, None),
    (INF, 21.706, (1.51633, 64.14)),
    (INF, 0.93, (1.50847, 61.19)),  # 30
    (INF, 0.000082, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541743B2/example-18")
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
