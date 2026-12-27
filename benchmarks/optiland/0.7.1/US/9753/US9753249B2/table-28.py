"""US9753249B2/table-28: camera lens, 7 elements, 7.91 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.91 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.838, 1.88, (1.689, 31.1)),  # 1
    (4.039, 1.349, None),
    (21.717, 1.386, (1.804, 46.6)),
    (-33.263, 0.901, None),
    (INF, -0.632, None),  # 5: stop
    (4.816, 1.806, (1.835, 42.7)),
    (4.36, 1.283, None),
    (-10.279, 2.766, (1.772, 49.6)),
    (-5.511, 0.1, None),
    (10.374, 3.7, (1.804, 46.6)),  # 10
    (-5.48, 0.01, (1.514, 38.8)),
    (-5.48, 3.304, (1.847, 23.8)),
    (20.794, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.065, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753249B2/table-28")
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
