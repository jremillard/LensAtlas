"""US10884229B2/objective-4: microscope objective, 16 elements, 1.803 mm, NA 1.486. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.35852

ROWS = [  # radius, thickness, index
    (6.6546, 2.1476, 1.738),  # 1
    (62.1642, 2.7471, None),
    (-25.6406, 0.9971, 1.63775),
    (2.5957, 1.85, None),
    (-2.5361, 3.4091, 1.755),  # 5
    (13.8634, 3.5551, 1.56907),
    (-5.4558, 0.3597, None),
    (-97.71, 0.75, 1.63775),
    (26.7569, 2.7708, 1.43875),
    (-10.2057, 0.8771, None),  # 10
    (19.3432, 0.75, 1.63775),
    (6.7129, 5.4936, 1.43875),
    (-8.2427, 0.75, 1.755),
    (-73.5, 0.1894, None),
    (10.2146, 4.6469, 1.43875),  # 15
    (-21.228, 0.95, 1.63775),
    (8.2417, 6.716, 1.43875),
    (-14.7319, 0.15, None),
    (32.1203, 2.2496, 1.56907),
    (-32.1203, 0.2097, None),  # 20
    (8.5504, 3.398, 1.56907),
    (37.8958, 0.12, None),
    (2.8995, 3.26, 1.755),
    (2.8807, 0.75, 1.51823),
    (INF, 0.15, 1.51495),  # 25
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10884229B2/objective-4")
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
