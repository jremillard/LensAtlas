"""US9746644B2/table-28: camera lens, 7 elements, 4.533 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.533 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.36451391, 0.738, (1.517, 64.17)),  # 1
    (3.814840722, 4.177, None),
    (-5.869742397, 4.088, (2.001, 29.13)),
    (-7.859911743, 0.288, None),
    (INF, -0.238, None),  # 5: stop
    (7.089738144, 0.628, (2.001, 29.13)),
    (-19.00560145, 0.085, None),
    (-13.80805002, 2.24, (1.785, 25.72)),
    (6.184277598, 0.191, None),
    (9.170687832, 2.757, (1.497, 81.61)),  # 10
    (-3.239441719, 0.089, None),
    (-3.182834401, 0.3, (2.003, 19.32)),
    (-4.929389706, 5.084, None),
    (9.455933568, 2.116, (1.702, 41.15)),
    (49.24152469, 1.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.685, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746644B2/table-28")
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
