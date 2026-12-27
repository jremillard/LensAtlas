"""US10241301B2/embodiment-10: wide-angle lens, 6 elements, 1.62 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.62 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.783, 2.261, (1.718, 54.5)),  # 1
    (1.926, 1.324, None),
    (22.816, 1.677, (1.657, 32.3)),
    (10.688, 0.172, None),
    (-52.228, 1.364, (1.821, 23.8)),  # 5
    (-5.403, 0.129, None),
    (INF, 0.57, None),  # 7: stop
    (-8.338, 2.425, (1.79, 46.5)),
    (-3.979, 0.177, None),
    (9.757, 2.597, (1.727, 53.3)),  # 10
    (-18.223, 0.311, None),
    (4.186, 1.995, (1.695, 20)),
    (4.631, 0.825, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.361, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241301B2/embodiment-10")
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
