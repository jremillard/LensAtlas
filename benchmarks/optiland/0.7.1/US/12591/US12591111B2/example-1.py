"""US12591111B2/example-1: camera lens, 9 elements, 6.897 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.897 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.734, 0.92, (1.546, 56)),  # 1: stop
    (12.479, 0.065, None),
    (12.093, 0.28, (1.546, 56)),
    (14.467, 0.062, None),
    (9.129, 0.26, (1.687, 18.4)),  # 5
    (4.775, 0.466, None),
    (-48.0, 0.325, (1.546, 56)),
    (-53.114, 0.278, None),
    (50.934, 0.4, (1.667, 20.4)),
    (20.518, 0.587, None),  # 10
    (11.504, 0.5, (1.57, 37.4)),
    (15.852, 0.517, None),
    (3.582, 0.452, (1.546, 56)),
    (12.821, 0.092, None),
    (17.0, 0.38, (1.57, 37.4)),  # 15
    (16.313, 0.769, None),
    (6.016, 0.503, (1.546, 56)),
    (2.039, 0.37, None),
    (INF, 0.11, (1.518, 64.2)),
    (INF, 0.79, None),  # 20
]

CONICS = {
    7: 82.7021,
    8: 42.8501,
    9: 5.8806,
    10: -4.3158,
    11: -32.0457,
    12: -83.0221,
    13: -4.3714,
    14: -31.5006,
    15: -32.6222,
    16: 11.9115,
    17: -69.6098,
    18: -6.9418,
}  # by surface

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12591111B2/example-1")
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
