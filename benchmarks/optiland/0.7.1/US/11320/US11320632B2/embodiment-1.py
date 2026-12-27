"""US11320632B2/embodiment-1: camera lens, 7 elements, 4.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.3 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.8301, 0.772, (1.544, 56.1)),  # 1: stop
    (6.2991, 0.1447, None),
    (8.2729, 0.2, (1.661, 20.4)),
    (3.5691, 0.1696, None),
    (3.7311, 0.3337, (1.544, 56.1)),  # 5
    (3.762, 0.047, None),
    (2.6622, 0.23, (1.544, 56.1)),
    (5.15, 0.4686, None),
    (-1000.0, 0.3109, (1.661, 20.4)),
    (-1000.0, 0.197, None),  # 10
    (1000.0, 0.5668, (1.639, 23.5)),
    (-1000.0, 0.1428, None),
    (1.688, 0.5353, (1.534, 55.7)),
    (1.173, 0.2666, None),
    (INF, 0.11, (1.518, 64.2)),  # 15
    (INF, 0.68, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11320632B2/embodiment-1")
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
