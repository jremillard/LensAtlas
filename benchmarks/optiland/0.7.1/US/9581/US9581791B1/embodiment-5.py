"""US9581791B1/embodiment-5: camera lens, 6 elements, 2.621 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.621 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.96636309, 2.0, (1.835, 42.7)),  # 1
    (5.653617366, 5.119, None),
    (25.92500341, 1.017, (1.835, 42.7)),
    (4.558423113, 5.0, None),
    (7.422119846, 1.582, (1.846, 24.57)),  # 5
    (252.7484919, 3.468, None),
    (INF, 0.523, None),  # 7: stop
    (21.77183468, 1.966, (1.669, 49.37)),
    (-2.957683742, 0.5, (1.847, 23.8)),
    (-10.53741358, 0.1, None),  # 10
    (10.80776185, 2.286, (1.517, 64.13)),
    (-13.99698006, 3.955, None),
    (INF, 1.5, (1.517, 64.13)),
    (INF, 1.043, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581791B1/embodiment-5")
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
