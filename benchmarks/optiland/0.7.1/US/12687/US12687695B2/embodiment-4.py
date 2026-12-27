"""US12687695B2/embodiment-4: camera lens, 12 elements, 36.495 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 36.495 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.757, 4.163, (1.804, 46.57)),  # 1: stop
    (-2207.146, 1.742, None),
    (-924.555, 1.1, (1.5891, 61.25)),
    (20.975, 7.148, None),
    (-23.199, 1.1, (1.7847, 25.72)),  # 5
    (192.113, 2.06, None),
    (524.129, 8.188, (1.881, 40.16)),
    (-24.208, 2.057, None),
    (-22.593, 3.094, (1.6034, 38.01)),
    (47.169, 0.0, None),  # 10
    (47.169, 11.688, (1.4565, 90.27)),
    (-44.129, 1.006, None),
    (68.094, 7.573, (1.9229, 20.88)),
    (-77.206, 2.088, None),
    (-50.982, 3.499, (1.6034, 38.01)),  # 15
    (32.911, 0.0, None),
    (32.911, 15.52, (1.554, 71.76)),
    (-47.028, 0.4, None),
    (38.153, 8.933, (1.5714, 71.62)),
    (-55.367, 0.0, None),  # 20
    (-55.367, 1.177, (1.6989, 30.05)),
    (22.217, 1.348, None),
    (23.421, 17.447, (1.5941, 60.47)),
    (160.673, 21.107, None),
]

ELEMENTS = {
    1: 1,
    2: 3,
    3: 5,
    4: 7,
    5: 9,
    6: 11,
    7: 13,
    8: 15,
    9: 17,
    10: 19,
    11: 21,
    12: 23,
}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687695B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
