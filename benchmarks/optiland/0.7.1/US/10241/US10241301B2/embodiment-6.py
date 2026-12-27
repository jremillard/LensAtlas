"""US10241301B2/embodiment-6: wide-angle lens, 7 elements, 2.16 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.16 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-33.844, 1.044, (1.697, 55.5)),  # 1
    (3.963, 5.711, None),
    (8.649, 2.2, (1.517, 64.2)),
    (3.188, 0.614, None),
    (3.568, 1.665, (1.847, 23.8)),  # 5
    (3.011, 0.606, None),
    (INF, 0.027, None),  # 7: stop
    (4.35, 1.818, (1.804, 46.5)),
    (-7.343, 0.612, None),
    (16.294, 2.497, (1.678, 55.2)),  # 10
    (-1.971, 0.013, (1.514, 38.8)),
    (-1.971, 2.248, (1.847, 23.8)),
    (-5.947, 1.044, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 2.257, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241301B2/embodiment-6")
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
