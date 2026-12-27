"""US9696522B2/embodiment-6: wide-angle lens, 5 elements, 1.11 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.11 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.171, 1.0, (1.544, 55.9)),  # 1
    (4.882, 1.799, None),
    (71.873, 0.75, (1.544, 55.9)),
    (2.519, 0.34, None),
    (2.655, 2.053, (1.639, 23.5)),  # 5
    (INF, 1.604, None),
    (INF, 0.394, None),  # 7: stop
    (2.034, 1.491, (1.544, 55.9)),
    (-0.626, 0.07, None),
    (-0.602, 2.099, (1.639, 23.5)),  # 10
    (-1.636, 0.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.0, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.2535, 7.8093e-03, -5.4449e-04, 2.1659e-05, -5.179e-07, 7.1042e-09, -4.3031e-11),
    2: (0.90671, 1.9433e-02, -2.0406e-03, 1.2942e-03, -1.0085e-04, 1.6085e-08, -7.0171e-18),
    3: (99.0, 2.1788e-02, -3.4258e-03, 5.6928e-04, -1.0204e-04, 3.1202e-06, -1.1498e-07),
    4: (0.28357, 3.2803e-02, -9.681e-03, -2.4689e-04, -1.811e-04, 2.7672e-06, 2.4571e-07),
    5: (0.0041445, 2.2499e-03, -1.6875e-03, -6.314e-04, -6.8121e-05, 8.1337e-16, -2.4579e-18),
    6: (0.0, -9.9334e-04, -3.3648e-03, -7.6851e-04, 4.2297e-04, -3.0217e-16, -6.7564e-18),
    8: (1.3701, -5.3855e-02, 5.3107e-02, -2.0335e-01, 2.9135e-01, -1.8291e-01, 0.0),
    9: (-1.0401, 7.8459e-01, -9.164e-01, 5.0887e-01, -2.0484e-01, 1.2569e-01, 3.8463e-02),
    10: (-1.78, 4.0965e-01, -5.977e-01, 2.4072e-01, 2.8318e-02, -2.3096e-02, -4.0272e-02),
    11: (-1.0931, 5.0655e-02, 1.5957e-02, -1.4433e-02, 5.2743e-03, -6.9639e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9696522B2/embodiment-6")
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
