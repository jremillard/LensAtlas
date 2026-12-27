"""US10007086B2/embodiment-7: camera lens, 10 elements, 3.67 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.67 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.558, 0.8, (1.77, 44.1)),  # 1
    (2.598, 1.863, None),
    (-15.029, 0.619, (1.697, 29.5)),
    (7.467, 0.01, (1.502, 38.8)),
    (7.467, 1.789, (1.993, 29.1)),  # 5
    (-13.068, 0.1, None),
    (INF, 0.1, None),  # 7: stop
    (9.13, 1.814, (1.789, 40.6)),
    (-7.088, 0.01, (1.502, 38.8)),
    (-7.088, 0.6, (1.993, 29.1)),  # 10
    (10.084, 0.476, None),
    (-16.775, 2.198, (1.789, 40.6)),
    (-5.482, 0.1, None),
    (32.709, 1.634, (1.789, 40.6)),
    (-14.789, 0.1, None),  # 15
    (8.596, 2.787, (1.789, 40.6)),
    (13.556, 1.5, None),
    (INF, 0.4, (1.509, 64.2)),
    (INF, 1.999, None),
]

ELEMENTS = {1: 1, 2: 3, 4: 5, 5: 8, 7: 10, 8: 12, 9: 14, 10: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007086B2/embodiment-7")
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
