"""US12235518B2/embodiment-5: wide-angle lens, 10 elements, 9.684 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11  # not given in the patent
EPD = 9.684 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.36, 1.64, (1.75, 52)),  # 1
    (48.08, 0.2, None),
    (9.05, 0.76, (1.5, 80)),
    (4.84, 2.85, None),
    (-10.2, 0.6, (1.64, 60)),  # 5
    (24.61, 0.82, None),
    (-18.97, 2.0, (1.8, 46)),
    (-10.13, 0.2, None),
    (13.86, 2.02, (1.88, 40)),
    (-49.19, 0.5, None),  # 10
    (INF, 2.37, None),  # 11: stop
    (-13.63, 0.84, (1.8, 22)),
    (20.97, 0.74, None),
    (-33.69, 2.62, (1.56, 70)),
    (-8.54, 0.2, None),  # 15
    (14.75, 3.5, (1.6, 70)),
    (-13.73, 3.59, None),
    (-9.03, 0.96, (1.64, 33)),
    (-31.52, 0.4, None),
    (45.61, 1.71, (1.88, 40)),  # 20
    (-32.93, 6.5, None),
]

ELEMENTS = {
    1: 1,
    2: 3,
    3: 5,
    4: 7,
    5: 9,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12235518B2/embodiment-5")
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
