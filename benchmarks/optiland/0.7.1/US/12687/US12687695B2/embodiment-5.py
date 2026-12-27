"""US12687695B2/embodiment-5: camera lens, 12 elements, 36.493 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 36.493 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.836, 4.214, (1.804, 46.57)),  # 1: stop
    (-1106.053, 3.407, None),
    (-206.835, 2.956, (1.5891, 61.25)),
    (21.269, 6.412, None),
    (-20.976, 1.612, (1.7847, 25.72)),  # 5
    (231.79, 2.075, None),
    (3160.842, 5.322, (1.881, 40.16)),
    (-24.257, 5.218, None),
    (-23.186, 1.624, (1.6034, 38.01)),
    (54.244, 0.0, None),  # 10
    (54.244, 9.206, (1.4565, 90.27)),
    (-35.073, 0.4, None),
    (72.437, 7.058, (1.9229, 20.88)),
    (-71.17, 2.366, None),
    (-50.389, 4.5, (1.6034, 38.01)),  # 15
    (32.574, 0.0, None),
    (32.574, 13.09, (1.554, 71.76)),
    (-46.293, 1.501, None),
    (35.245, 8.803, (1.5714, 71.62)),
    (-57.172, 0.0, None),  # 20
    (-57.172, 1.1, (1.6989, 30.05)),
    (25.803, 5.263, None),
    (30.838, 5.861, (1.5941, 60.47)),
    (-425.564, 29.772, None),
]

ELEMENTS = {
    1: 1,
    2: 3,
    3: 5,
    4: 7,
    5: 9,
    6: 11,
    7: 13,
    8: 15,
    9: 17,
    10: 19,
    11: 21,
    12: 23,
}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687695B2/embodiment-5")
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
