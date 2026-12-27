"""US11215796B2/table-5: camera lens, 5 elements, 3.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4494, None),  # 1: stop
    (1.4171, 0.6222, (1.5, 81.6)),
    (6.1293, 0.1352, None),
    (6.4985, 0.2, (1.82, 24.1)),
    (3.6556, 0.3879, None),  # 5
    (-16.6572, 0.5265, (1.54, 56.1)),
    (-5.4332, 0.5539, None),
    (7.0915, 0.5315, (1.54, 56.1)),
    (-4.511, 0.5214, None),
    (9.5622, 0.224, (1.54, 55.7)),  # 10
    (1.1582, 0.3309, None),
    (INF, 0.11, (1.52, 64.2)),
    (INF, 0.1964, None),
]

CONICS = {
    2: -0.1318,
    3: 32.3832,
    4: 36.1029,
    5: 9.2164,
    6: 72.2586,
    7: 14.1959,
    8: -0.0162,
    9: 0.5055,
    10: -64.7681,
    11: -7.5811,
}  # by surface

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11215796B2/table-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in CONICS:
            extra = {"conic": CONICS[number]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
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
