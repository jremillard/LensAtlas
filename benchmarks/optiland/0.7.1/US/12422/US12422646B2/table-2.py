"""US12422646B2/table-2: camera lens, 7 elements, 2.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.5, 1.05, (1.531, 55.7)),  # 1
    (3.188, 2.25, None),
    (-33.203, 0.75, (1.544, 56)),
    (3.022, 0.661, None),
    (8.102, 3.4, (1.632, 23)),  # 5
    (-11.389, 0.22, None),
    (-23.59, 0.95, (1.632, 23)),
    (10.23, 0.14, None),
    (INF, 0.2, None),  # 9: stop
    (6.945, 2.215, (1.497, 81.5)),  # 10
    (-4.133, 0.1, None),
    (4.121, 2.411, (1.531, 55.7)),
    (-4.222, 0.1, None),
    (-3.729, 0.95, (1.632, 23)),
    (-26.01, 1.0, None),  # 15
    (INF, 0.8, (1.517, 64.1)),
    (INF, 1.926, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422646B2/table-2")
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
