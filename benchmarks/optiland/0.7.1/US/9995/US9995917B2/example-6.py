"""US9995917B2/example-6: camera lens, 15 elements, 10 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 10 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (109.3808, 0.811, (1.84666, 23.78)),  # 1
    (17.8785, 2.598, (1.7725, 49.6)),
    (-149.785, 0.057, None),
    (16.2454, 1.89, (1.79952, 42.22)),
    (99.9704, 0.659, None),  # 5
    (36.8176, 0.577, (1.618, 63.33)),
    (7.3686, 2.361, None),
    (-17.6091, 0.58, (1.618, 63.33)),
    (7.8685, 1.226, (1.8, 29.85)),
    (26.7206, 8.618, None),  # 10
    (-8.5721, 0.58, (1.834, 37.16)),
    (13.5215, 2.443, (1.57501, 41.5)),
    (-14.1398, 0.437, None),
    (INF, 1.0, None),  # 14: stop
    (50.5887, 2.127, (1.84666, 23.78)),  # 15
    (-34.9812, 6.647, None),
    (13.6384, 3.262, (1.497, 81.54)),
    (-39.6005, 3.126, None),
    (-54.1676, 0.464, (1.744, 44.78)),
    (9.0886, 3.305, (1.497, 81.54)),  # 20
    (-14.8285, 0.057, None),
    (64.8979, 1.241, (1.58913, 61.14)),
    (-33.2219, 0.847, None),
    (-12.6101, 0.461, (1.8061, 33.27)),
    (-46.0468, 0.427, None),  # 25
    (27.3313, 2.042, (1.62299, 58.16)),
    (-27.487, 5.206, None),
    (INF, 21.053, (1.51633, 64.14)),
    (INF, 0.00296, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9995917B2/example-6")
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
