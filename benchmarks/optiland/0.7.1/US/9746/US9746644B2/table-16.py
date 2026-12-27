"""US9746644B2/table-16: camera lens, 7 elements, 3.835 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.835 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.3303477, 1.567, (1.801, 34.97)),  # 1
    (7.201526838, 5.554, None),
    (-14.97872833, 1.605, (1.517, 64.2)),
    (8.900238667, 1.591, None),
    (21.49737805, 15.387, (2.001, 29.13)),  # 5
    (-15.1552055, 0.958, None),
    (INF, -0.908, None),  # 7: stop
    (7.759056776, 7.244, (1.497, 81.61)),
    (-6.759201894, 0.05, None),
    (-6.877606035, 0.865, (2.003, 19.32)),  # 10
    (12.63686271, 0.764, None),
    (INF, 1.277, (2.001, 29.13)),
    (-11.578229, 1.543, None),
    (10.74721896, 3.522, (1.749, 35.28)),
    (-68.76326554, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.698, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746644B2/table-16")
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
