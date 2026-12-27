"""US10228535B2/embodiment-2: wide-angle lens, 6 elements, 1.9 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.9 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.817, 0.8, (1.818, 23.8)),  # 1
    (2.75, 2.53, None),
    (4.858, 0.8, (1.818, 23.8)),
    (2.852, 0.573, None),
    (6.068, 2.124, (1.818, 23.8)),  # 5
    (-16.9, 0.133, None),
    (-7.843, 3.17, (1.818, 23.8)),
    (-4.452, -0.159, None),
    (INF, 0.509, None),  # 9: stop
    (6.376, 2.253, (1.818, 23.8)),  # 10
    (-6.655, 0.182, None),
    (-4.528, 3.468, (1.818, 23.8)),
    (-8.443, 0.5, None),
    (INF, 0.4, (1.509, 64.2)),
    (INF, 1.217, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10228535B2/embodiment-2")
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
