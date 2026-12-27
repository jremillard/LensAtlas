"""US10203484B2/embodiment-4: camera lens, 6 elements, 3.424 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.424 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.44749113, 3.743, (1.646, 53.81)),  # 1
    (3.467764375, 3.045, None),
    (-85.77732511, 3.507, (2.003, 19.32)),
    (-16.08019123, 0.559, None),
    (-6.023474643, 5.0, (1.622, 59.37)),  # 5
    (-6.662393423, 0.05, None),
    (INF, 0.514, None),  # 7: stop
    (10.55942956, 5.0, (1.593, 68.62)),
    (-4.890551494, 0.116, None),
    (-4.752212769, 1.0, (2.003, 19.32)),  # 10
    (-10.79771251, 0.05, None),
    (11.79403333, 3.533, (1.593, 68.62)),
    (-20.73414644, 0.409, None),
    (INF, 1.0, (1.517, 64.13)),
    (INF, 4.147, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10203484B2/embodiment-4")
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
