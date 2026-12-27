"""US9405095B2/example-4: camera lens, 9 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (81.50514, 8.543, (1.8061, 33.27)),  # 1
    (612.45693, 7.471, None),
    (53.44536, 10.255, (1.834, 37.16)),
    (71.74002, 1.51, None),
    (114.64171, 8.593, (1.53715, 74.81)),  # 5
    (-487.45056, 3.333, (1.84666, 23.78)),
    (30.52797, 18.693, None),
    (INF, 10.168, None),  # 8: stop
    (-27.39761, 1.613, (1.51742, 52.43)),
    (158.78094, 12.547, (1.618, 63.33)),  # 10
    (-39.10354, 0.133, None),
    (548.33896, 5.111, (1.71299, 53.87)),
    (-74.49228, 15.19, None),
    (124.10376, 11.75, (1.497, 81.54)),
    (-106.99366, 4.0, (1.54814, 45.79)),  # 15
    (-2419.83302, 40.818, None),
    (INF, 1.333, (1.5168, 64.2)),
    (INF, 0.267, None),
    (INF, 1.733, (1.5168, 64.2)),
    (INF, 7.789, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405095B2/example-4")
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
