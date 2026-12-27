"""US12320959B2/example-8: camera lens, 5 elements, 2.44 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.44 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.7128, 0.4203, (1.62, 23.5)),
    (4.3151, 0.2421, None),
    (-10.5328, 0.22, (1.63, 20.4)),
    (-21.8161, 0.2235, None),  # 5
    (3.815, 0.3549, (1.63, 20.4)),
    (186.6171, 0.2448, None),
    (-1.3411, 0.6649, (1.62, 23.5)),
    (-0.9309, 0.03, None),
    (1.4358, 0.4867, (1.62, 23.5)),  # 10
    (0.8085, 0.5397, None),
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.2631, None),
]

CONICS = {
    2: -1.856,
    3: -95.5881,
    4: 92.6518,
    5: 99.0,
    6: -20.7715,
    7: 99.0,
    8: 0.0215,
    9: -1.8511,
    10: -0.6412,
    11: -3.6464,
}  # by surface

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12320959B2/example-8")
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
