"""US10203478B1/embodiment-2: miniature camera lens, 7 elements, 3.898 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.898 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.06, None),  # 1: stop
    (-10.203, 0.22, (1.6613, 20.37)),
    (-29.641, 0.025, None),
    (2.255, 0.467, (1.755, 51.16)),
    (15.573, 0.478, None),  # 5
    (23.335, 0.21, (1.8211, 24.06)),
    (6.344, 0.115, None),
    (-12.885, 0.312, (1.6509, 21.52)),
    (-10.982, 0.556, None),
    (-2.304, 0.695, (1.5352, 56.09)),  # 10
    (-1.05, 0.03, None),
    (7.816, 0.679, (1.5352, 56.09)),
    (5.166, 0.05, None),
    (3.329, 0.32, (1.6713, 19.24)),
    (1.281, 0.641, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.5408e-02, 8.5345e-03, -3.8006e-03, -6.5181e-02, 5.9095e-02, 1.1812e-02, -2.1354e-02),
    3: (0.0, 4.597e-02, -6.2107e-02, 2.4987e-02, -2.8238e-02, -4.6129e-02, 1.1946e-01, -6.0677e-02),
    4: (1.1032, 4.0341e-02, -6.4724e-02, 8.5483e-02, -4.1168e-02, -6.1986e-02, 1.1784e-01, -4.3729e-02),
    5: (56.203, -4.0474e-02, 5.8701e-02, -9.405e-02, 1.6576e-01, -2.9345e-02, -1.6261e-01, 1.3397e-01),
    6: (0.0, -1.0921e-01, -4.2163e-02, 5.5995e-02, -8.3324e-03, 6.3579e-03, 0.0, 0.0),
    7: (0.0, -2.4547e-02, 1.4468e-03, 2.1266e-02, -5.2313e-03, -9.6808e-03, 0.0, 0.0),
    8: (-28.556, -1.9035e-02, 6.0725e-02, 4.5441e-03, -2.0699e-02, 4.3804e-03, 6.0394e-03, -6.108e-03),
    9: (26.595, -5.9535e-02, 3.4011e-02, -6.2703e-03, 1.2979e-02, 2.5532e-03, -2.6197e-04, -5.7896e-04),
    10: (-0.092098, 1.5134e-02, 1.5177e-02, 8.1897e-04, -1.6834e-03, -5.4484e-04, 1.2104e-04, -1.4653e-05),
    11: (-2.9664, -6.0359e-02, 3.8554e-02, -5.0551e-03, -5.0749e-04, -1.077e-04, -1.6935e-05, -4.382e-06),
    12: (0.51026, -7.5191e-03, -1.5719e-03, -1.8456e-04, -3.2412e-05, -7.4375e-06, 2.6421e-06, 2.344e-07),
    13: (-0.67195, -1.4343e-02, -2.1011e-03, 1.4956e-04, -8.1753e-05, 5.8162e-06, 1.3216e-06, -1.5873e-07),
    14: (-3.9843, -3.9488e-02, 3.835e-03, -2.3719e-04, 1.4913e-05, 2.909e-06, -2.6011e-07, -5.3834e-08),
    15: (-5.9402, -2.6109e-02, 3.1423e-03, -4.3607e-05, -1.8234e-05, 3.3034e-07, 7.5829e-08, -6.422e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10203478B1/embodiment-2")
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
