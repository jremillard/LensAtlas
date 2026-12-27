"""US10203484B2/embodiment-3: camera lens, 6 elements, 3.133 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.133 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.06858721, 5.0, (1.592, 67.02)),  # 1
    (4.902623177, 5.083, None),
    (-50.27573594, 1.0, (1.592, 67.02)),
    (5.28482509, 6.289, None),
    (8.156101376, 1.615, (1.834, 37.29)),  # 5
    (-52.15251242, 2.843, None),
    (INF, 1.008, None),  # 7: stop
    (17.62206835, 1.669, (1.623, 58.12)),
    (-3.569767174, 0.005, None),
    (-3.569767174, 1.0, (2.002, 19.32)),  # 10
    (-9.586705053, 2.701, None),
    (7.668903113, 1.633, (1.589, 61.25)),
    (64.06146642, 1.151, None),
    (INF, 1.0, (1.517, 64.13)),
    (INF, 3.003, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10203484B2/embodiment-3")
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
