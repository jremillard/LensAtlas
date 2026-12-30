"""Camera lens, 11 elements, 84.48 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (81.547, 8.428, 1.497),  # 1
    (-1130.66, 0.1, None),
    (56.023, 7.804, 1.497),
    (208.933, 0.1, None),
    (40.209, 8.425, 1.8042),  # 5
    (110.263, 1.18, None),
    (178.204, 2.5, 1.72825),
    (29.845, 8.856, None),
    (582.447, 3.226, 1.84666),
    (-135.665, 1.5, 1.744),  # 10
    (43.352, 19.544, None),
    (INF, 3.403, None),
    (137.971, 1.5, 1.62004),
    (27.463, 6.645, 1.83481),
    (-116.833, 1.418, None),  # 15
    (-54.872, 4.333, 1.62588),
    (-175.705, 1.474, None),
    (99.865, 4.5, 1.834),
    (-61.446, 4.316, None),
    (-44.291, 2.654, 1.84666),  # 20
    (-847.695, 17.656, None),
    (INF, 2.8, 1.5168),
    (INF, 0.524, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8498063B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
