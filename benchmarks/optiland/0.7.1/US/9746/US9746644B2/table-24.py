"""US9746644B2/table-24: camera lens, 7 elements, 4.285 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.285 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.46574314, 4.419, (1.801, 34.97)),  # 1
    (5.930065998, 4.974, None),
    (-10.03338648, 1.436, (1.517, 52.15)),
    (8.211715891, 0.963, None),
    (19.16592746, 1.46, (2.001, 29.13)),  # 5
    (-20.47782682, 5.108, None),
    (INF, -0.17, None),  # 7: stop
    (22.79714099, 6.805, (1.497, 81.61)),
    (-9.570480436, 0.05, None),
    (25.65755676, 2.386, (1.497, 81.61)),  # 10
    (-12.33592322, 0.702, None),
    (-8.277631083, 0.44, (2.003, 19.32)),
    (-17.93796859, 0.048, None),
    (14.84627122, 3.895, (1.497, 81.61)),
    (-16.98672118, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 6.214, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746644B2/table-24")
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
