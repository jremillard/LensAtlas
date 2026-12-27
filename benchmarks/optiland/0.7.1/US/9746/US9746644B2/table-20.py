"""US9746644B2/table-20: camera lens, 7 elements, 3.831 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.831 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.05832437, 1.283, (1.954, 32.32)),  # 1
    (5.651125581, 5.194, None),
    (-8.135000056, 7.458, (2.001, 29.13)),
    (-13.10085429, 0.05, None),
    (16.93276835, 8.933, (1.954, 32.32)),  # 5
    (-68.44351455, 1.126, None),
    (INF, -0.471, None),  # 7: stop
    (8.551222971, 6.092, (1.497, 81.61)),
    (-5.195931855, 0.049, None),
    (-5.336467194, 0.775, (2.003, 19.32)),  # 10
    (15.95246574, 0.417, None),
    (64.96933489, 1.429, (2.001, 29.13)),
    (-10.4343441, 1.692, None),
    (10.30584733, 2.19, (1.904, 31.32)),
    (40.84363142, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.495, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746644B2/table-20")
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
