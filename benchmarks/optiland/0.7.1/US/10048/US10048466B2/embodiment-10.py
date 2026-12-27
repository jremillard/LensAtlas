"""US10048466B2/embodiment-10: wide-angle lens, 7 elements, 2.88 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.88 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.354, 1.03, (1.8, 42.2)),  # 1
    (3.446, 2.88, None),
    (9.988, 0.82, (1.62, 60.3)),
    (3.422, 0.9, None),
    (6.978, 3.94, (1.923, 18.9)),  # 5
    (5.332, 0.25, None),
    (INF, 0.27, None),  # 7: stop
    (8.101, 2.82, (1.804, 46.6)),
    (-5.422, 1.63, None),
    (10.975, 3.52, (1.62, 60.3)),  # 10
    (-3.462, 0.01, (1.514, 38.8)),
    (-3.461, 0.6, (1.847, 23.8)),
    (-8.798, 0.5, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.5, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 3.53, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10048466B2/embodiment-10")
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
