"""US10228535B2/embodiment-1: wide-angle lens, 6 elements, 1.8 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.8 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.518, 0.8, (2.051, 17)),  # 1
    (3.118, 2.837, None),
    (5.365, 0.8, (1.654, 32.2)),
    (2.777, 0.8, None),
    (7.943, 2.256, (2.051, 17)),  # 5
    (-11.533, 0.16, None),
    (-5.895, 3.083, (2.051, 17)),
    (-5.484, -0.063, None),
    (INF, 0.163, None),  # 9: stop
    (8.73, 3.833, (2.051, 17)),  # 10
    (-6.58, 0.286, None),
    (-3.707, 1.446, (1.816, 23.8)),
    (-6.216, 0.5, None),
    (INF, 0.4, (1.508, 64.2)),
    (INF, 1.2, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10228535B2/embodiment-1")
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
