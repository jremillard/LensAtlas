"""US12078784B2/example-6: camera lens, 5 elements, 2.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-15.289, 0.283, (1.55, 56.1)),  # 1
    (9.5185, 0.7513, None),
    (INF, 0.0965, None),  # 3: stop
    (3.3731, 0.5746, (1.55, 56.1)),
    (-3.872, 0.2095, None),  # 5
    (2.1206, 0.2607, (1.67, 20.3)),
    (2.0833, 0.2011, None),
    (100.0, 1.2697, (1.55, 56.1)),
    (-0.943, 0.028, None),
    (4.8533, 0.6908, (1.67, 20.3)),  # 10
    (0.8332, 0.4774, None),
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.1249, None),
]

CONICS = {
    1: -77.9496,
    2: -71.1466,
    4: -23.8633,
    5: 19.3888,
    6: -2.8034,
    7: -3.3657,
    8: -99.0,
    9: -1.1647,
    10: -19.6386,
    11: -3.8583,
}  # by surface

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12078784B2/example-6")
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
