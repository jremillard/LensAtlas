"""US12591111B2/example-2: camera lens, 9 elements, 6.779 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.779 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.736, 0.913, (1.546, 56)),  # 1: stop
    (12.06, 0.065, None),
    (11.75, 0.296, (1.546, 56)),
    (15.278, 0.062, None),
    (9.526, 0.24, (1.677, 19.2)),  # 5
    (4.734, 0.46, None),
    (-108.003, 0.309, (1.546, 56)),
    (-82.587, 0.271, None),
    (32.856, 0.375, (1.667, 20.4)),
    (15.616, 0.569, None),  # 10
    (9.574, 0.498, (1.57, 37.4)),
    (13.603, 0.552, None),
    (3.677, 0.42, (1.546, 56)),
    (19.242, 0.09, None),
    (19.402, 0.401, (1.57, 37.4)),  # 15
    (16.481, 0.75, None),
    (6.114, 0.49, (1.546, 56)),
    (2.013, 0.37, None),
    (INF, 0.11, (1.518, 64.2)),
    (INF, 0.79, None),  # 20
]

CONICS = {
    7: -94.0701,
    8: 94.7821,
    9: 26.7287,
    10: -10.3246,
    11: -26.8951,
    12: -94.9971,
    13: -4.5669,
    14: -26.6451,
    15: -44.4683,
    16: 11.6714,
    17: -86.9396,
    18: -7.0478,
}  # by surface

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12591111B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in CONICS:
            extra = {"conic": CONICS[number]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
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
