"""US9746644B2/table-4: camera lens, 7 elements, 3.773 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.773 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (91.9059304, 10.0, (1.702, 41.15)),  # 1
    (11.54781947, 8.786, None),
    (-25.49434231, 2.813, (1.497, 81.61)),
    (11.28795431, 3.135, None),
    (79.75428662, 24.953, (2.001, 29.13)),  # 5
    (-20.70987422, 3.682, None),
    (INF, -1.169, None),  # 7: stop
    (10.31965728, 10.0, (1.497, 81.61)),
    (-9.486835121, 0.072, None),
    (-9.486835121, 2.04, (2.003, 19.32)),  # 10
    (15.69633821, 0.915, None),
    (26.46228192, 4.02, (1.85, 32.27)),
    (-15.63539952, 0.482, None),
    (12.15684657, 8.402, (2.001, 29.13)),
    (27.87626561, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.592, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746644B2/table-4")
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
