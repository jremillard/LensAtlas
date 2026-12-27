"""US10558015B2/embodiment-3: miniature camera lens, 6 elements, 2.808 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.808 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.398124, 7.214, (1.702, 41.15)),  # 1
    (7.117272355, 5.788, None),
    (-13.29213699, 10.0, (2.003, 19.32)),
    (-18.37509887, 7.005, None),
    (5.039114804, 1.398, (1.514, 56.8)),  # 5
    (-15.53136631, -0.14, None),
    (INF, 2.378, None),  # 7: stop
    (-18.68613609, 0.577, (1.661, 20.4)),
    (4.086545927, 0.141, None),
    (4.927609282, 2.974, (1.565, 58)),  # 10
    (-4.551946605, 1.389, None),
    (9.184876531, 1.916, (1.514, 56.8)),
    (4.845500046, 0.8, None),
    (INF, 0.5, (1.517, 64.13)),
    (INF, 0.371, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.1318519, 6.405246e-05, 2.278341e-05, -3.672908e-06, 3.748457e-07),
    6: (3.120384, 2.103942e-03, -1.050629e-04, 6.168906e-06, -1.224682e-07),
    8: (-14.94442, -1.598286e-03, -9.177115e-04, 1.011405e-04, -4.919835e-06),
    9: (0.02744228, -7.291825e-03, 9.730714e-05, 1.101816e-06, -6.849076e-07),
    10: (-7.864013, 1.405243e-04, 1.837602e-04, -2.173368e-05, 7.328496e-07),
    11: (-2.263702, -3.919567e-03, 2.683449e-04, -1.229452e-05, 4.222621e-07),
    12: (-42.06923, -1.679499e-03, -3.51852e-04, 5.047353e-05, -3.851055e-06),
    13: (-7.030803, -2.640099e-03, -4.507651e-05, -2.600391e-05, 1.161811e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10558015B2/embodiment-3")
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
