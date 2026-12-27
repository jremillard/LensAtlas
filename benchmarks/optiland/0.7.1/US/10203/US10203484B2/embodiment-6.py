"""US10203484B2/embodiment-6: camera lens, 6 elements, 2.124 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.124 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.10767651, 5.0, (2.001, 29.13)),  # 1
    (6.132862678, 5.989, None),
    (815.0717393, 1.0, (1.599, 66.37)),
    (4.444833556, 5.803, None),
    (13.03307924, 5.0, (1.849, 34.26)),  # 5
    (-18.90345949, 2.151, None),
    (INF, 2.115, None),  # 7: stop
    (13.09930283, 1.689, (1.593, 68.62)),
    (-4.530224397, 0.173, None),
    (-4.20527175, 1.0, (2.003, 19.32)),  # 10
    (-12.07694553, 0.05, None),
    (10.89874425, 1.698, (1.593, 68.62)),
    (-12.47490715, 0.169, None),
    (INF, 1.0, (1.517, 64.13)),
    (INF, 5.027, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10203484B2/embodiment-6")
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
