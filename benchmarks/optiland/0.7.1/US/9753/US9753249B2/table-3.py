"""US9753249B2/table-3: camera lens, 7 elements, 8.58 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.58 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.842, 0.75, (1.603, 38)),  # 1
    (-19.922, 0.1, None),
    (13.634, 1.429, (1.8, 42.2)),
    (-38.766, 0.198, None),
    (INF, 0.615, None),  # 5: stop
    (-12.943, 5.0, (1.847, 23.8)),
    (-12.011, 0.2, None),
    (21.398, 1.653, (1.741, 52.6)),
    (-36.036, 0.1, None),
    (12.976, 3.529, (1.806, 40.9)),  # 10
    (-5.501, 0.01, (1.514, 38.8)),
    (-5.499, 3.8, (1.847, 23.8)),
    (7.779, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.579, None),
]

CONICS = {6: 1.0004, 7: -1.7157}  # by surface

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753249B2/table-3")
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
