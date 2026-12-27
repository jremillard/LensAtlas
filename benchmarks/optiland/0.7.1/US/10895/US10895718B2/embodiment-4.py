"""US10895718B2/embodiment-4: wide-angle lens, 7 elements, 4.33 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.33 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.14, 0.311, (1.545, 56.1)),  # 1
    (-3.3, 0.01, None),
    (2.345, 0.571, (1.544, 56)),
    (5.088, 0.086, None),
    (INF, 0.421, None),  # 5: stop
    (INF, 0.609, (1.544, 56)),
    (-4.856, -0.291, None),
    (INF, 0.557, None),
    (-6.376, 0.484, (1.679, 18.4)),
    (790.184, 0.407, None),  # 10
    (-4.313, 0.662, (1.566, 37.4)),
    (377.43, 0.01, None),
    (2.316, 0.6, (1.544, 56)),
    (-3.495, 0.45, None),
    (2.459, 0.478, (1.534, 55.9)),  # 15
    (1.037, 0.8, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-19.106, -1.084e-03, 1.1103e-02, -3.6513e-03, 7.2643e-04, -5.6621e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-21.771, 4.4736e-03, 1.1193e-02, -1.3221e-03, -4.6498e-04, 2.2202e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-0.85374, -1.1849e-02, 3.4939e-03, 1.0733e-03, -9.7407e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (3.9437, -5.1868e-02, 1.8844e-02, -1.0031e-02, 1.8715e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.389e-02, 4.2599e-03, -1.4718e-02, 1.1526e-02, -3.929e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-1.1129, -5.9691e-02, 4.1854e-03, 6.3342e-03, -4.4393e-03, 1.6932e-04, 0.0, 0.0, 0.0, 0.0),
    9: (7.9521, -9.303e-02, -3.3424e-02, 6.4081e-02, -3.5287e-02, 6.2839e-03, 2.7802e-04, 0.0, 0.0, 0.0),
    10: (0.0, -3.0642e-02, -2.2074e-02, 2.1407e-02, -8.1098e-03, 1.0632e-03, 3.0514e-05, 0.0, 0.0, 0.0),
    11: (-19.814, 4.3404e-03, 4.2108e-02, -6.0838e-02, 3.8287e-02, -1.349e-02, 2.7224e-03, -2.9193e-04, 1.2823e-05, 0.0),
    12: (-99.0, -2.0923e-01, 1.4816e-01, -7.3204e-02, 2.3522e-02, -4.517e-03, 4.9613e-04, -2.8492e-05, 6.4903e-07, 0.0),
    13: (-12.475, 6.7127e-02, -1.7372e-02, -1.1104e-02, 6.8918e-03, -1.781e-03, 2.5444e-04, -2.0444e-05, 8.5756e-07, -1.4535e-08),
    14: (-1.0, 3.0857e-01, -1.7625e-01, 5.5769e-02, -1.1595e-02, 1.5938e-03, -1.3912e-04, 7.1809e-06, -1.9046e-07, 1.7895e-09),
    15: (-0.96533, -1.2053e-01, 9.689e-03, 3.4321e-03, -9.7147e-04, 1.1662e-04, -7.9746e-06, 3.2199e-07, -7.1616e-09, 6.7709e-11),
    16: (-3.5413, -6.1356e-02, 1.2616e-02, -1.7469e-03, 2.2222e-04, -2.5669e-05, 2.0869e-06, -1.0203e-07, 2.6692e-09, -2.8708e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895718B2/embodiment-4")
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
