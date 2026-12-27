"""US9835828B2/embodiment-3: miniature camera lens, 5 elements, 1.637 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.637 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.10381, 3.987681, (1.59349, 67)),  # 1
    (8.02849, 1.888867, None),
    (8.6763, 1.263001, (1.565, 58)),
    (2.07582, 6.067796, None),
    (4.85728, 1.483846, (1.544, 55.9)),  # 5
    (-18.6661, 1.947349, None),
    (INF, 0.05, None),  # 7: stop
    (4.79202, 1.721188, (1.565, 58)),
    (-1.63991, 0.05, None),
    (-5.81032, 0.675266, (1.65, 21.4)),  # 10
    (3.72688, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 1.664576, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.561604, -9.48305e-05, -8.0913e-06, -2.22454e-07, -1.25388e-09, 2.12795e-10, -2.84873e-12),
    4: (-0.769902, -3.73734e-04, 1.79004e-05, -8.08178e-06, -7.15612e-07, -2.65426e-08, 4.45177e-10),
    5: (1.891372, -3.31859e-03, 9.1762e-04, -1.49506e-04, 1.83726e-05, -1.68483e-08, 9.54242e-16),
    6: (13.456665, 5.6357e-03, 1.71347e-03, -4.01635e-04, 8.52429e-05, 2.49661e-08, 2.37675e-15),
    8: (5.869302, -8.07898e-03, -1.03092e-02, 8.64127e-03, -1.07801e-02, 2.4989e-08, 4.36061e-09),
    9: (-0.913048, 4.02125e-02, -5.79468e-02, 2.44807e-02, -6.08307e-03, 8.37106e-09, -1.04306e-09),
    10: (-27.195254, -5.46897e-02, -2.85402e-02, 9.11427e-03, -2.74455e-03, -1.77469e-09, -4.28806e-10),
    11: (-23.067663, -1.30741e-02, -4.28132e-03, 1.72354e-03, -2.12727e-04, -7.24727e-08, -9.16929e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835828B2/embodiment-3")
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
