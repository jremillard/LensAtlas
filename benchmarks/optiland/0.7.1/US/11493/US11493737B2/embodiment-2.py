"""US11493737B2/embodiment-2: miniature camera lens, 7 elements, 6.395 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.395 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.618471181, 0.441, (2.001, 29.13)),  # 1
    (-24.86156152, -0.131, None),
    (INF, 0.179, None),  # 3: stop
    (-432.7166802, 0.216, (1.583, 30.2)),
    (6.211919599, 0.767, None),  # 5
    (-52.72204695, 0.311, (1.661, 20.4)),
    (16.68296883, 0.05, None),
    (12.59511741, 2.304, (1.565, 58)),
    (-4.967558536, 1.236, None),
    (-2.808731413, 1.545, (1.565, 58)),  # 10
    (-2.643138591, 0.05, None),
    (37.54058936, 0.578, (1.64, 23.3)),
    (-6.025577081, 0.05, None),
    (4.675086583, 0.904, (1.661, 20.4)),
    (1.857980678, 1.5, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.999, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.515672e-03, -9.793959e-05, -1.21414e-04, 1.094388e-05),
    2: (0.0, 3.222128e-03, -8.774391e-04, -7.530876e-06, 4.78714e-06),
    4: (0.0, 5.981639e-03, -5.732172e-04, 5.617946e-05, -1.075006e-06),
    5: (0.0, -5.857957e-03, 1.261473e-04, -6.336189e-05, -1.547612e-06),
    6: (0.0, 2.278942e-03, -2.349167e-03, 1.900883e-04, -1.404849e-05),
    7: (0.0, 3.419243e-03, -1.981604e-03, 2.483727e-04, -1.205946e-05),
    8: (-50.0, 2.055166e-04, -5.498487e-04, 9.252405e-05, -5.923414e-06),
    9: (0.6281703, -3.088031e-03, 3.950284e-04, -3.777554e-05, 3.078891e-06),
    10: (-1.074549, 2.235962e-03, 1.735728e-04, 2.36932e-06, -2.571639e-07),
    11: (-2.641517, -4.555544e-03, 4.53199e-04, -2.854883e-05, 7.240814e-07),
    12: (-26.53801, -3.717478e-03, 5.439178e-05, 0.0, 4.325807e-08),
    13: (-50.0, -3.244719e-03, 4.891966e-05, -1.260243e-06, -1.431215e-07),
    14: (-5.557222, -4.605976e-03, 8.999759e-05, 5.820044e-06, -1.929266e-08),
    15: (-3.653961, -2.821213e-03, 7.587529e-05, 0.0, 3.458214e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11493737B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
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
