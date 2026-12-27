"""US12687695B2/embodiment-6: camera lens, 12 elements, 36.496 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 36.496 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.602, 7.228, (1.6134, 44.11)),  # 1: stop
    (939.232, 5.109, None),
    (-178.532, 3.675, (1.5168, 64.2)),
    (18.134, 9.755, None),
    (-21.446, 1.096, (1.7618, 26.61)),  # 5
    (151.343, 2.014, None),
    (204.42, 5.604, (1.881, 40.16)),
    (-22.259, 1.503, None),
    (-20.736, 1.1, (1.6034, 38.01)),
    (37.434, 0.0, None),  # 10
    (37.434, 10.478, (1.4586, 90.19)),
    (-33.871, 0.4, None),
    (60.261, 5.0, (1.9229, 20.88)),
    (-215.65, 4.249, None),
    (-120.731, 1.0, (1.6034, 38.01)),  # 15
    (25.202, 0.0, None),
    (25.202, 14.271, (1.554, 71.76)),
    (-43.08, 1.5, None),
    (29.723, 8.368, (1.5714, 71.62)),
    (-74.717, 0.0, None),  # 20
    (-74.717, 3.525, (1.7995, 42.25)),
    (18.848, 1.773, None),
    (20.117, 16.802, (1.5935, 67)),
    (1481.882, 20.034, None),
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
    lens = Optic("US12687695B2/embodiment-6")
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
