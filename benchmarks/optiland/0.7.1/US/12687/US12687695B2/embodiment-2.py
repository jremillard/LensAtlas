"""US12687695B2/embodiment-2: camera lens, 12 elements, 35.993 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 35.993 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.6, 4.11, (1.804, 46.57)),  # 1: stop
    (-850.0, 2.64, None),
    (-215.0, 1.21, (1.5891, 61.25)),
    (21.7, 7.45, None),
    (-21.7, 1.1, (1.7847, 25.72)),  # 5
    (215.0, 2.06, None),
    (850.0, 6.4, (1.881, 40.16)),
    (-24.0, 3.16, None),
    (-22.683, 2.7, (1.6034, 38.01)),
    (50.66, 0.0, None),  # 10
    (50.66, 10.31, (1.4565, 90.27)),
    (-37.87, 0.4, None),
    (72.36, 8.27, (1.9229, 20.88)),
    (-72.36, 2.11, None),
    (-50.66, 2.04, (1.6034, 38.01)),  # 15
    (33.41, 0.0, None),
    (33.41, 15.52, (1.554, 71.76)),
    (-46.9, 0.43, None),
    (38.0, 9.96, (1.5714, 71.62)),
    (-55.0, 0.0, None),  # 20
    (-55.0, 1.1, (1.6989, 30.05)),
    (24.0, 1.56, None),
    (25.84, 10.71, (1.5941, 60.47)),
    (403.2, 26.26, None),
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
    lens = Optic("US12687695B2/embodiment-2")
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
