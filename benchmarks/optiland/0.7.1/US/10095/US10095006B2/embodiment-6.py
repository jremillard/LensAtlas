"""US10095006B2/embodiment-6: camera lens, 5 elements, 13.47 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 13.47 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -2.113, None),  # 1: stop
    (4.922290279, 3.339, (1.565, 58)),
    (-53.74224765, 0.084, None),
    (9.092012059, 0.544, (1.661, 20.4)),
    (4.21042992, 0.966, None),  # 5
    (3.683586509, 0.451, (1.514, 56.8)),
    (3.501874076, 3.337, None),
    (-45.38228587, 1.548, (1.661, 20.4)),
    (-7.397222308, 1.008, None),
    (-12.11698556, 0.653, (1.607, 26.6)),  # 10
    (11.89928321, 0.1, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 1.772, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2667223, 5.501814e-05, 6.020574e-07, 5.261289e-07, -3.124943e-08),
    3: (-49.19163, 1.597687e-04, 1.306779e-05, -1.030069e-06, 2.978434e-08),
    4: (0.9119808, -2.542099e-03, 6.291991e-05, 5.358407e-06, -1.904403e-07),
    5: (0.2759591, -3.169664e-03, 9.450519e-05, -4.647883e-06, 1.499067e-06),
    6: (-0.5453671, -7.332879e-03, 5.37645e-05, -7.735317e-06, 2.630914e-06),
    7: (0.01856485, -1.014661e-02, -9.620627e-05, 2.261729e-06, 4.760222e-07),
    8: (-30.72781, -2.853164e-03, -3.514561e-04, -4.10366e-07, -2.223779e-06),
    9: (-0.0179736, 4.983882e-04, -3.504405e-04, 8.19119e-06, -1.911541e-07),
    10: (1.20962, -3.81812e-03, 2.374534e-04, 3.655519e-06, -3.9163e-07),
    11: (-50.0, -4.368756e-03, 1.66132e-04, -1.267749e-06, -9.890951e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10095006B2/embodiment-6")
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
