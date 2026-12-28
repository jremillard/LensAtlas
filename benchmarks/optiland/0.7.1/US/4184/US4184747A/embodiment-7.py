"""US4184747A/embodiment-7: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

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
    (-1.2045, 0.1201, 1.6223),  # 1
    (4.4908, 0.6746, 1.72),
    (-1.8164, 3.9253, None),
    (3.3632, 0.6322, 1.4925),
    (-2.165, 0.2061, 1.80741),  # 5
    (-194.4296, 0.0346, None),
    (2.3253, 0.8565, 1.4925),
    (-1.6894, 0.3704, 1.58406),
    (-15.077, 0.0237, None),
    (1.2718, 0.4323, 1.4925),  # 10
    (7.1807, 0.0237, None),
    (0.9081, 0.8896, 1.8061),
    (0.5, 0.1594, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4184747A/embodiment-7")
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
