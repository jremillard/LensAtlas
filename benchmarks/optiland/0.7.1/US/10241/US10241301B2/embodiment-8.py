"""US10241301B2/embodiment-8: wide-angle lens, 7 elements, 1.68 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.68 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (118.493, 0.8, (1.733, 54)),  # 1
    (3.447, 5.5, None),
    (27.211, 4.0, (1.779, 40.6)),
    (3.531, 0.177, None),
    (4.33, 2.7, (1.847, 23.8)),  # 5
    (5.212, 0.363, None),
    (INF, 0.02, None),  # 7: stop
    (5.483, 3.0, (1.804, 46.5)),
    (-6.792, 0.06, None),
    (5.863, 3.0, (1.678, 55.2)),  # 10
    (-2.698, 0.01, (1.514, 38.8)),
    (-2.698, 1.427, (1.847, 23.8)),
    (-12.233, 0.799, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.263, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241301B2/embodiment-8")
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
