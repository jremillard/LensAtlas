"""US10101567B2/embodiment-5: miniature camera lens, 5 elements, 2.583 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.583 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (121.0713015, 1.123, (1.565, 58)),  # 1
    (10.73882962, 9.941, None),
    (-17.51288505, 1.342, (1.565, 58)),
    (6.057528058, 3.379, None),
    (INF, 0.023, None),  # 5: stop
    (13.1152926, 2.979, (1.565, 58)),
    (-3.562236175, 0.05, None),
    (5.608987826, 2.157, (1.565, 58)),
    (-3.601823934, 0.05, None),
    (-9.61887433, 0.589, (1.661, 20.4)),  # 10
    (3.216343606, 0.6, None),
    (INF, 0.5, (1.517, 64.13)),
    (INF, 3.145, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.096638, 1.423236e-05, -4.688942e-09, 1.105885e-12, 3.681933e-13),
    2: (-0.1736442, -3.198816e-04, 5.498503e-07, 2.980582e-09, -3.181181e-11),
    3: (4.616371, 1.883255e-03, 4.54343e-05, -4.057059e-06, 5.679644e-08),
    4: (-1.741697, 9.548778e-03, 4.725792e-04, 2.2383e-05, 1.637049e-05),
    6: (49.20524, -7.173599e-03, -1.027153e-04, -3.232394e-04, 3.649625e-06),
    7: (-0.4090187, 2.504421e-03, -6.158708e-05, -2.398587e-05, 3.054398e-07),
    8: (-1.155536, 9.150915e-04, 4.423606e-04, -5.138777e-05, 5.763998e-07),
    9: (-2.76858, 1.778559e-03, -1.046906e-04, -3.626403e-05, 3.37066e-06),
    10: (-31.44677, -3.566682e-03, -8.243487e-04, 9.531651e-05, 2.236222e-06),
    11: (-1.673261, 5.105067e-03, -1.518376e-03, 3.339651e-04, -1.497535e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10101567B2/embodiment-5")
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
