"""US10215967B2/embodiment-5: camera lens, 5 elements, 4.787 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.787 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.12160025, 5.234, (2.001, 29.13)),  # 1
    (5.016962923, 14.853, None),
    (INF, 0.2, None),  # 3: stop
    (251.2507512, 4.544, (1.834, 37.29)),
    (-11.93321553, 0.2, None),  # 5
    (10.37058103, 4.914, (1.497, 81.56)),
    (-11.47659126, 0.364, None),
    (-9.668074693, 3.0, (2.002, 19.32)),
    (174.4276302, 0.2, None),
    (14.82576129, 5.084, (1.497, 81.56)),  # 10
    (-15.64687455, 4.407, None),
    (INF, 1.0, (1.517, 64.13)),
    (INF, 1.005, None),
]

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215967B2/embodiment-5")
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
