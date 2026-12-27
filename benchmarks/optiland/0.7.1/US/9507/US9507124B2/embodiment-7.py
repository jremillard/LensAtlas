"""US9507124B2/embodiment-7: wide-angle lens, 4 elements, 1.39 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.39 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.853, 0.3, (1.634, 23.8)),  # 1
    (0.778, 0.901, None),
    (INF, 0.108, None),  # 3: stop
    (14.162, 0.839, (1.544, 55.9)),
    (-0.926, 0.07, None),  # 5
    (3.541, 0.786, (1.544, 55.9)),
    (-0.517, 0.04, None),
    (-0.535, 0.288, (1.634, 23.8)),
    (111.111, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.597, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.28491, 7.3867e-01, -1.1827e+00, 1.7394e+00, -1.6373e+00, 5.469e-01, 0.0, 0.0),
    2: (-3.5515, 2.2686e+00, -5.992e-01, -7.6155e+00, 3.8873e+01, -5.3419e+01, 0.0, 0.0),
    4: (-73.234, -1.7228e-01, -9.9089e-01, 1.3425e+01, -1.2275e+02, 4.1614e+02, -4.3296e+02, 0.0),
    5: (-0.029609, 2.0033e-01, -8.8009e-01, 1.5428e+00, -1.5927e+00, 2.1844e-01, 3.4862e-01, 0.0),
    6: (-3.3332, 1.6052e-01, -8.4492e-01, 2.4024e+00, -5.3668e+00, 5.7301e+00, -2.1166e+00, 0.0),
    7: (-3.3702, 1.2311e-01, -1.3219e+00, 4.8706e+00, -9.4193e+00, 8.5203e+00, -2.7152e+00, 0.0),
    8: (-2.7696, 1.1311e+00, -6.9197e+00, 2.1703e+01, -3.9623e+01, 4.2055e+01, -2.3515e+01, 5.3032e+00),
    9: (-2.5236, 7.5668e-01, -2.7181e+00, 5.7313e+00, -7.1923e+00, 5.2847e+00, -2.0792e+00, 3.326e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507124B2/embodiment-7")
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
