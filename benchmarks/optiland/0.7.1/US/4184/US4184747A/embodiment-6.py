"""US4184747A/embodiment-6: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius, thickness, index
    (-1.2313, 0.1912, 1.6223),  # 1
    (5.2779, 0.7503, 1.72),
    (-1.9104, 4.0201, None),
    (3.5266, 0.6867, 1.4925),
    (-2.1579, 0.2418, 1.80741),  # 5
    (-276.3533, 0.0349, None),
    (2.3788, 0.8602, 1.4925),
    (-1.8018, 0.3042, 1.58406),
    (-13.4725, 0.0239, None),
    (1.3574, 0.4179, 1.4925),  # 10
    (6.7428, 0.0239, None),
    (0.9872, 0.9893, 1.8061),
    (0.5416, 0.1608, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4184747A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
