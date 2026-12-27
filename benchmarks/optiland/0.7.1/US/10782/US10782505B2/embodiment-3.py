"""US10782505B2/embodiment-3: miniature camera lens, 6 elements, 6.26 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.26 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.692, None),  # 1: stop
    (1.875, 0.932, (1.545, 56)),
    (-234.52, 0.312, None),
    (-44.78, 0.302, (1.545, 56)),
    (-10.452, 0.049, None),  # 5
    (-52.949, 0.228, (1.688, 18.7)),
    (3.843, 0.622, None),
    (20.66, 0.237, (1.544, 56)),
    (4.564, 0.74, None),
    (-7.918, 0.563, (1.688, 18.7)),  # 10
    (-3.138, 0.559, None),
    (-4.169, 0.284, (1.544, 56)),
    (11.52, 0.284, None),
    (INF, 0.104, (1.517, 64.2)),
    (INF, 0.697, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.38099, 2.4961e-03, 3.6462e-03, -4.1635e-03, 2.6825e-03, -7.4082e-04, 0.0, 0.0),
    3: (-0.21398, 3.3599e-03, -4.9836e-04, -9.454e-04, -3.491e-04, 1.5053e-04, 0.0, 0.0),
    4: (0.17346, 1.5969e-02, -1.2591e-02, -1.2308e-02, 1.9833e-03, 6.4492e-03, -2.217e-03, 0.0),
    5: (37.038, -1.1135e-01, 3.1899e-01, -4.151e-01, 2.7154e-01, -8.7701e-02, 1.0937e-02, 0.0),
    6: (-61.721, -1.6947e-01, 4.8947e-01, -5.3938e-01, 3.2208e-01, -1.0207e-01, 1.2878e-02, 0.0),
    7: (-40.767, 3.5013e-02, 1.498e-01, -6.8981e-02, 4.6495e-04, 1.2505e-02, 0.0, 0.0),
    8: (2.2722, -3.6305e-02, 6.8713e-02, 3.6579e-02, -5.9897e-02, 2.5742e-02, -4.2318e-03, 0.0),
    9: (-27.473, 2.5954e-02, 2.2282e-02, 3.9623e-02, -3.5251e-02, 1.0669e-02, -1.6599e-03, 0.0),
    10: (16.199, -8.982e-03, -6.5438e-02, 4.2647e-02, -3.1728e-02, 1.0735e-02, -1.8866e-03, 7.0218e-05),
    11: (1.7739, 2.0933e-02, -5.9852e-02, 3.4404e-02, -1.6288e-02, 4.1795e-03, -5.3398e-04, 0.0),
    12: (-8.0952, -8.301e-02, -3.0989e-03, 2.7986e-02, -1.8011e-02, 6.0059e-03, -1.0268e-03, 0.0),
    13: (-26.636, -1.142e-01, 4.1967e-02, -1.1797e-02, 2.5825e-03, -6.2698e-04, 1.1416e-04, -9.3984e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782505B2/embodiment-3")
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
