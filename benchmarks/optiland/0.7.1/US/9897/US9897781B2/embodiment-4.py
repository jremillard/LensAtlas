"""US9897781B2/embodiment-4: miniature camera lens, 7 elements, 2.542 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.542 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (153.3564909, 2.701, (1.569, 56.04)),  # 1
    (11.71744914, 4.25, None),
    (21.04961596, 1.651, (1.565, 58)),
    (4.384084545, 5.85, None),
    (73.08444967, 19.822, (1.65, 21.4)),  # 5
    (-15.93878272, 3.954, None),
    (INF, 0.551, None),  # 7: stop
    (11.41188893, 2.735, (1.565, 58)),
    (-10.32376215, 0.33, None),
    (62.81882225, 0.919, (1.65, 21.4)),  # 10
    (4.933400396, 0.125, None),
    (6.180378697, 3.374, (1.565, 58)),
    (19.15970221, 3.619, None),
    (6.078123274, 2.25, (1.565, 58)),
    (-84.74711534, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.573, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (1.053686, 1.85418e-05, -6.853841e-07, -2.997699e-09, 4.597898e-11, -3.811553e-13, 2.299664e-15),
    4: (-0.7140615, -5.16815e-04, -1.858787e-06, -2.79562e-08, -1.099842e-09, -5.369989e-12, -9.457713e-14),
    5: (-50.0, -9.950603e-05, 7.125927e-07, 4.261462e-08, -1.123128e-09, -5.791488e-13, 5.072425e-14),
    6: (-13.36359, -1.480304e-04, 5.221857e-06, -8.495007e-08, -6.354748e-10, 3.080068e-11, -3.022796e-20),
    8: (0.6501926, 4.64225e-04, 7.542475e-06, -1.716285e-07, 8.499241e-10, -3.352676e-17, -3.07504e-20),
    9: (1.940566, 8.559678e-04, -2.31339e-07, 3.271241e-07, -9.004556e-09, -3.256601e-17, -3.058193e-20),
    10: (-50.0, -2.33153e-03, 3.046492e-05, 1.81248e-06, -6.342103e-08, -3.055759e-17, -3.12374e-20),
    11: (-1.906458, -8.457613e-04, 2.260404e-05, 1.441436e-06, -4.31262e-08, -3.306351e-17, -3.27069e-20),
    12: (-1.051345, -2.360056e-04, 3.147672e-05, -5.136061e-07, 3.897731e-09, -3.233877e-17, -2.696207e-20),
    13: (-44.71464, -1.194422e-03, 6.542294e-05, 3.297393e-07, -8.861264e-09, -3.028082e-17, -6.507101e-20),
    14: (-1.051531, -4.688312e-04, 2.438159e-06, -6.380285e-07, -1.713285e-08, -3.277482e-17, -3.610678e-20),
    15: (-50.0, 1.519997e-03, -5.932292e-05, -7.709145e-07, 2.157791e-08, -9.086728e-11, -3.445205e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9897781B2/embodiment-4")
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
