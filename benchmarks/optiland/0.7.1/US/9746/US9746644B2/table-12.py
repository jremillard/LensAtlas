"""US9746644B2/table-12: camera lens, 7 elements, 3.914 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.914 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.05852611, 3.164, (1.954, 32.32)),  # 1
    (7.480487937, 6.439, None),
    (-11.30554588, 12.282, (2.001, 29.13)),
    (-17.99057476, 0.05, None),
    (18.54440146, 1.743, (2.001, 29.13)),  # 5
    (114.1432833, 5.74, None),
    (INF, -0.458, None),  # 7: stop
    (10.85138127, 7.389, (1.497, 81.61)),
    (-6.580784396, 0.05, None),
    (-6.708363658, 1.032, (2.003, 19.32)),  # 10
    (21.08430831, 0.4, None),
    (48.3293426, 2.077, (2.001, 29.13)),
    (-13.02094229, 1.496, None),
    (10.95958734, 6.662, (2.001, 29.13)),
    (22.65563895, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.644, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746644B2/table-12")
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
