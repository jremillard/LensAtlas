"""US9746644B2/table-8: camera lens, 7 elements, 4.453 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.453 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.89177021, 2.636, (1.723, 37.99)),  # 1
    (8.976606614, 7.006, None),
    (-18.72051019, 2.141, (1.497, 81.61)),
    (10.64835241, 1.886, None),
    (35.05946111, 20.505, (2.001, 29.13)),  # 5
    (-18.14527415, 0.218, None),
    (INF, -0.168, None),  # 7: stop
    (10.90875419, 8.895, (1.497, 81.61)),
    (-10.45844348, 0.05, None),
    (-10.65150535, 1.389, (2.003, 19.32)),  # 10
    (15.21384764, 0.65, None),
    (21.17229398, 3.618, (1.904, 31.32)),
    (-18.07753423, 3.401, None),
    (10.96193363, 5.584, (2.001, 29.13)),
    (17.86340252, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.916, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746644B2/table-8")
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
