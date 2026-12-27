"""US9557530B2/embodiment-2: miniature camera lens, 6 elements, 3.33 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.33 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.156, None),  # 1: stop
    (1.792, 0.342, (1.544, 55.9)),
    (1.961, 0.097, None),
    (1.324, 0.245, (1.544, 55.9)),
    (1.73, 0.071, None),  # 5
    (1.926, 0.214, (1.544, 55.9)),
    (2.05, 0.256, None),
    (42.585, 0.669, (1.544, 55.9)),
    (-1.162, 0.082, None),
    (-0.737, 0.484, (1.65, 21.4)),  # 10
    (-1.517, 0.035, None),
    (1.465, 0.858, (1.535, 55.7)),
    (1.259, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.743, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.054007, -2.7553e-02, 5.7689e-02, -2.0343e-01, 3.3423e-01, -2.6114e-01, -1.604e-02, 0.0),
    3: (-8.4396, -1.0648e-01, -6.0032e-02, -5.2902e-02, 2.105e-01, -3.6068e-01, 5.099e-02, 0.0),
    4: (-3.5772, -2.9635e-02, -1.1689e-01, -4.0556e-01, 2.1513e-01, 3.2527e-01, -5.4953e-01, 0.0),
    5: (1.4637, -1.8898e-01, 9.3961e-02, -8.5834e-01, 3.4633e-01, 9.1488e-01, -6.7797e-01, 0.0),
    6: (1.8924, -4.0692e-01, 2.4836e-01, -7.8639e-01, 1.214e+00, -5.7359e-01, 2.99e-02, 0.0),
    7: (-9.3246, -7.8705e-02, -1.0176e-02, -3.8702e-01, 1.4648e+00, -1.6404e+00, 5.9649e-01, 0.0),
    8: (-1.3112, -3.9818e-02, -9.1419e-02, 3.3575e-01, -1.0175e+00, 1.4977e+00, -8.8453e-01, 1.4685e-01),
    9: (-5.1739, -1.509e-01, 8.5298e-03, -4.6691e-02, 1.1933e-01, -5.274e-02, 2.9173e-03, 0.0),
    10: (-4.8631, -2.2948e-01, 6.4197e-01, -1.4747e+00, 2.1851e+00, -1.7554e+00, 7.0899e-01, -1.2049e-01),
    11: (-16.457, -3.9191e-01, 7.9766e-01, -1.0267e+00, 8.5499e-01, -4.0601e-01, 9.9161e-02, -9.6925e-03),
    12: (-0.5626, -5.4367e-01, 5.1063e-01, -4.5969e-01, 2.7912e-01, -9.7579e-02, 1.7926e-02, -1.3572e-03),
    13: (-1.7704, -2.2783e-01, 1.4246e-01, -6.7803e-02, 2.137e-02, -4.1906e-03, 4.6013e-04, -2.1482e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557530B2/embodiment-2")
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
