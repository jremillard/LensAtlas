"""US10895716B2/embodiment-8: wide-angle lens, 6 elements, 2.2 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.2 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 0.284, (1.534, 62.9)),  # 1
    (3.506, 0.858, None),
    (INF, -0.004, None),  # 3: stop
    (4.241, 0.735, (1.567, 28.2)),
    (-1.304, -0.117, None),  # 5
    (INF, 0.146, None),
    (2.63, 0.2, (1.641, 19.4)),
    (1.503, 0.541, None),
    (-2.303, 0.663, (1.641, 19.4)),
    (-0.722, 0.02, None),  # 10
    (-44.05, 0.266, (1.641, 19.4)),
    (-5.877, 0.031, None),
    (-2.879, 0.351, (1.641, 19.4)),
    (1.119, 0.5, None),
    (INF, 0.21, (1.508, 64.2)),  # 15
    (INF, 0.428, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 3.3193e-01, -2.9839e-01, 3.7308e-01, -3.7853e-01, 2.7908e-01, -1.2245e-01, 2.1609e-02, 0.0, 0.0),
    2: (-6.436, 5.2318e-01, -5.4869e-01, 1.8824e+00, -3.8855e+00, 4.7978e+00, -2.3367e+00, 0.0, 0.0, 0.0),
    4: (-99.0, 1.0502e-01, -7.7063e-01, 1.6655e+00, -3.1505e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.53717, -3.0628e-01, 1.0136e+00, -3.1507e+00, 4.3929e+00, -2.8488e+00, 0.0, 0.0, 0.0, 0.0),
    7: (-59.836, -2.0307e-01, 2.214e-01, -5.7701e-01, 6.9399e-01, -4.4695e-01, 1.8573e-01, 0.0, 0.0, 0.0),
    8: (-2.2343, -2.9278e-01, 3.8684e-01, -4.0163e-01, 2.3412e-01, -5.1551e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-15.706, -2.2973e-02, 1.6467e-01, -4.481e-01, 7.7032e-01, -6.8728e-01, 3.0761e-01, -5.581e-02, 0.0, 0.0),
    10: (-1.2748, 5.5475e-01, -8.4599e-01, 8.1546e-01, -6.1104e-01, 3.831e-01, -1.4072e-01, 2.0141e-02, 0.0, 0.0),
    11: (-99.0, -4.2502e-01, 1.3042e+00, -1.9648e+00, 1.4258e+00, -5.5022e-01, 1.1063e-01, -9.1527e-03, 0.0, 0.0),
    12: (3.9005, -5.0145e-01, 1.9027e+00, -2.9787e+00, 2.5432e+00, -1.3061e+00, 4.161e-01, -8.0709e-02, 8.7416e-03, -4.0548e-04),
    13: (-43.68, 2.0801e-01, -4.3435e-01, 3.8704e-01, -1.8608e-01, 5.2359e-02, -8.683e-03, 7.9096e-04, -3.0681e-05, 0.0),
    14: (-1.06, -4.2118e-01, 2.8976e-01, -1.6398e-01, 7.5402e-02, -2.6744e-02, 6.696e-03, -1.0796e-03, 9.8992e-05, -3.8862e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895716B2/embodiment-8")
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
