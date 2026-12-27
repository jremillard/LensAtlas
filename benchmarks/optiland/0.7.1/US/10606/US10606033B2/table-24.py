"""US10606033B2/table-24: miniature camera lens, 7 elements, 2.936 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.936 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (69.71267258, 1.745, (1.565, 58)),  # 1
    (9.270067826, 5.806, None),
    (-51.85977487, 3.21, (1.497, 81.61)),
    (6.673018801, 9.752, None),
    (26.29692654, 6.976, (1.518, 58.96)),  # 5
    (-12.36279678, -0.044, None),
    (INF, 2.199, None),  # 7: stop
    (10.13972299, 5.903, (1.565, 58)),
    (-8.460758726, 1.188, None),
    (-21.33414366, 1.279, (1.661, 20.4)),  # 10
    (4.231422687, 0.821, None),
    (6.517515126, 6.335, (1.565, 58)),
    (-4.400108588, 0.426, None),
    (14.32042164, 1.72, (1.661, 20.4)),
    (8.412891426, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.078, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.433933e-06, 5.609725e-09, 1.541678e-11, -9.804783e-14),
    2: (0.0, -1.452185e-04, -1.594589e-07, 6.636487e-09, -1.254856e-10),
    8: (0.5111588, -1.345456e-04, -8.855242e-06, 2.397949e-07, -1.529222e-08),
    9: (-13.71205, -2.389682e-04, -1.243576e-05, -4.111459e-07, 9.407077e-09),
    10: (9.665421, -7.479551e-04, -6.626993e-06, -4.123902e-08, 1.126886e-08),
    11: (-5.113418, 7.749378e-04, -4.001418e-05, 1.461897e-06, -2.185525e-08),
    12: (-8.120128, 1.084045e-03, -2.069454e-05, 1.011778e-07, 5.51013e-09),
    13: (-3.137365, -1.098578e-04, 2.236554e-05, -1.29732e-06, 2.259613e-08),
    14: (-35.50208, -2.157951e-03, 4.148424e-05, -3.273827e-06, -7.74796e-09),
    15: (-18.99907, -2.728863e-03, 2.435592e-06, 6.742245e-07, -1.989825e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606033B2/table-24")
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
