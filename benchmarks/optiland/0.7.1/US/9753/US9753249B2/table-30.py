"""US9753249B2/table-30: camera lens, 7 elements, 7.91 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.91 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.008, 0.75, (1.606, 43.7)),  # 1
    (4.609, 1.085, None),
    (24.811, 1.33, (1.804, 46.6)),
    (-26.226, 0.7, None),
    (INF, -0.605, None),  # 5: stop
    (6.227, 3.42, (1.804, 46.6)),
    (5.909, 1.045, None),
    (-13.187, 2.55, (1.741, 52.6)),
    (-5.426, 0.1, None),
    (11.388, 3.58, (1.804, 46.6)),  # 10
    (-5.501, 0.01, (1.514, 38.8)),
    (-5.499, 3.8, (1.847, 23.8)),
    (17.246, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.22, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753249B2/table-30")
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
