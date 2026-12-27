"""US10539760B2/embodiment-1: wide-angle lens, 6 elements, 3.73 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.73 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.088, 1.2, (1.804, 46.5)),  # 1
    (4.463, 3.503, None),
    (-10.033, 3.252, (1.671, 19.3)),
    (136.986, 0.096, None),
    (11.841, 3.821, (2.001, 25.5)),  # 5
    (-11.942, 0.38, None),
    (INF, 0.785, None),  # 7: stop
    (-76.923, 2.145, (1.534, 55.9)),
    (-3.378, 0.1, None),
    (9.126, 1.072, (1.671, 19.3)),  # 10
    (2.417, 0.385, None),
    (9.789, 2.488, (1.534, 55.9)),
    (-6.71, 2.686, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.328, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.976, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (1.4656, 1.5043e-03, -2.0863e-05, 5.6194e-07, 1.3219e-09, 9.0575e-21, 1.4053e-22),
    4: (99.0, 2.5891e-03, 1.2067e-04, -1.3124e-05, 8.684e-07, 9.0576e-21, 1.4053e-22),
    8: (74.043, 3.9627e-03, -2.1505e-04, 1.9791e-05, -2.1542e-06, 4.1685e-21, -1.8438e-31),
    9: (-8.0182, -4.175e-03, 3.3188e-04, -2.649e-05, -4.1959e-08, 4.1688e-21, -1.8438e-31),
    10: (1.0722, -1.4963e-02, 5.9341e-04, -2.1653e-05, 7.4099e-07, 4.1688e-21, 0.0),
    11: (-4.6213, -1.218e-03, 4.873e-05, -1.0213e-05, -2.144e-07, 4.1688e-21, 0.0),
    12: (-13.862, 6.9472e-03, 1.4267e-04, -1.3328e-04, 1.4507e-05, -6.1035e-07, 3.1934e-09),
    13: (-0.68163, 8.389e-05, 9.1025e-04, -2.3154e-04, 3.4275e-05, -2.2099e-06, 5.004e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10539760B2/embodiment-1")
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
