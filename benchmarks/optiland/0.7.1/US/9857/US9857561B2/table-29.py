"""US9857561B2/table-29: miniature camera lens, 7 elements, 3.452 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.452 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.52475757, 1.409, (1.565, 58)),  # 1
    (7.095868657, 4.726, None),
    (-93.12318973, 1.242, (1.565, 58)),
    (5.03277111, 2.001, None),
    (14.34601057, 11.698, (1.607, 26.6)),  # 5
    (-10.05362889, -0.158, None),
    (INF, 0.211, None),  # 7: stop
    (6.436040992, 2.159, (1.514, 56.8)),
    (-7.640462339, 0.396, None),
    (-8.058056389, 1.493, (1.65, 21.4)),  # 10
    (7.600252278, 1.08, None),
    (-21.79394584, 0.619, (1.565, 58)),
    (-8.04758084, 0.05, None),
    (9.284964536, 1.983, (1.565, 58)),
    (-56.93055249, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 4.797, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.05973392, 8.151584e-08, -6.606151e-09, -7.085778e-11, -6.054551e-13, -5.065678e-15, -4.501928e-17),
    2: (-0.08316653, -2.344915e-04, -3.006971e-06, -8.124672e-09, -2.616763e-11, -2.689161e-12, -1.445008e-13),
    3: (-50.0, 2.78963e-05, 5.616761e-07, 4.097552e-09, 9.570813e-11, -2.853402e-12, 2.348759e-13),
    4: (-0.131227, -4.102682e-05, -1.015516e-05, -4.982658e-07, -1.131219e-08, -5.708462e-10, 1.688358e-23),
    5: (-4.132301, -1.848435e-04, -2.402459e-06, -6.85631e-08, -7.457045e-09, 1.333413e-10, 1.898407e-21),
    6: (-2.431655, 3.775399e-04, 2.130797e-05, -1.524096e-06, 4.195883e-07, 3.30951e-21, 1.861825e-24),
    8: (-0.09656932, -2.30718e-05, -1.259995e-05, -4.223874e-06, -5.263166e-08, 5.655511e-20, 1.375553e-23),
    9: (1.350724, -3.369358e-04, -2.36751e-05, -8.069944e-07, 1.532576e-07, -2.377184e-20, -8.362126e-24),
    10: (-0.7143066, 1.942302e-04, -1.794238e-06, -5.050823e-08, 4.166664e-07, 2.674264e-20, 8.271856e-24),
    11: (-0.4235914, -2.100668e-04, 4.425008e-05, 3.93185e-06, -1.23246e-07, -1.827355e-20, -2.277402e-24),
    12: (17.69886, -2.797876e-04, 1.119047e-05, 7.416076e-07, 1.617131e-07, 8.922979e-21, 3.054412e-24),
    13: (-1.433793, 3.359876e-04, 1.506527e-05, 1.843888e-06, 8.706837e-08, 1.029737e-20, -7.000034e-25),
    14: (0.01445362, -1.172433e-05, 4.606361e-06, 2.41785e-07, 2.238882e-09, -2.963311e-10, -2.483807e-11),
    15: (-43.54508, 1.01385e-04, 5.240296e-06, 2.315317e-07, 3.766035e-09, -2.834867e-10, -3.576029e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857561B2/table-29")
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
