"""US10203484B2/embodiment-2: camera lens, 6 elements, 3.22 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.22 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.50383959, 1.333, (1.806, 40.73)),  # 1
    (2.760266226, 2.118, None),
    (952.4680298, 1.654, (2.002, 19.32)),
    (-10.33767361, 0.348, None),
    (-5.848965726, 4.36, (1.806, 40.73)),  # 5
    (-5.720412939, 0.2, None),
    (INF, 1.178, None),  # 7: stop
    (22.21817872, 2.783, (1.593, 68.62)),
    (-3.127070653, 0.01, None),
    (-3.127070653, 1.158, (2.002, 19.32)),  # 10
    (-5.833948357, 1.178, None),
    (150.2215993, 1.504, (1.593, 68.62)),
    (-11.09936717, 2.15, None),
    (INF, 1.0, (1.517, 64.13)),
    (INF, 3.005, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10203484B2/embodiment-2")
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
