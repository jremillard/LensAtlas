"""US10241301B2/embodiment-9: wide-angle lens, 7 elements, 1.68 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.68 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-119.108, 0.812, (1.799, 42.3)),  # 1
    (2.657, 0.788, None),
    (8.343, 2.449, (1.564, 60.8)),
    (2.58, 0.718, None),
    (3.218, 2.227, (1.847, 23.8)),  # 5
    (2.363, 0.35, None),
    (INF, 0.02, None),  # 7: stop
    (3.34, 1.965, (1.804, 46.5)),
    (-4.757, 0.442, None),
    (6.89, 2.147, (1.678, 55.2)),  # 10
    (-1.669, 0.01, (1.514, 38.8)),
    (-1.669, 1.039, (1.847, 23.8)),
    (-4.581, 0.862, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.847, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241301B2/embodiment-9")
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
