"""US9170400B2/embodiment-5: miniature camera lens, 6 elements, 5.47 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.47 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.577, 0.662, (1.544, 55.9)),  # 1
    (10.277, 0.115, None),
    (INF, 0.429, None),  # 3: stop
    (5.533, 0.3, (1.65, 21.4)),
    (3.011, 0.42, None),  # 5
    (-32.051, 1.023, (1.544, 55.9)),
    (-7.133, 0.442, None),
    (-5.116, 0.3, (1.544, 55.9)),
    (-5.692, 0.053, None),
    (11.928, 1.285, (1.544, 55.9)),  # 10
    (-1.784, 0.416, None),
    (-11.431, 0.45, (1.535, 55.7)),
    (1.485, 0.7, None),
    (INF, 0.37, (1.517, 64.2)),
    (INF, 0.543, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.4135, -9.694e-04, 5.3512e-04, 4.0954e-04, -2.8029e-04, 8.5124e-05, 4.8763e-05),
    2: (-1.0, 8.4522e-03, 1.5008e-03, 1.9909e-03, -6.7625e-04, -5.6166e-04, 4.6338e-04),
    4: (-2.2991, -4.8792e-02, -1.9238e-03, -4.2968e-03, 8.2036e-04, 6.2275e-05, -6.4731e-04),
    5: (-4.9808, -1.8128e-02, -2.3896e-03, 9.6417e-04, -6.6859e-04, -8.1471e-05, 4.8787e-05),
    6: (3.0, -1.3105e-02, -5.3979e-04, -1.7333e-04, -6.2323e-04, 4.0376e-05, 3.2766e-06),
    7: (2.9751, -2.4973e-02, -4.4316e-03, -6.7514e-05, -4.6883e-05, -7.5032e-06, 0.0),
    8: (4.5611, 9.7054e-03, 5.4908e-04, -8.696e-04, 4.6688e-04, -5.9519e-05, 2.3709e-06),
    9: (2.1663, 2.3573e-03, 2.7852e-03, 2.5116e-04, -2.1363e-06, -8.0634e-06, 0.0),
    10: (-20.0, -5.9323e-03, 3.9806e-04, -4.9017e-04, 6.4372e-05, 9.3697e-06, -1.5531e-06),
    11: (-6.1133, -2.8753e-03, 1.5337e-03, -1.0319e-03, 1.815e-04, -2.6402e-06, -9.4239e-07),
    12: (-1.0, -2.9779e-02, 5.4311e-04, 6.5969e-04, -3.5757e-05, -3.563e-06, 2.4855e-07),
    13: (-5.9948, -2.3111e-02, 3.2477e-03, -3.1469e-04, 1.4292e-05, -1.2185e-07, -8.0503e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9170400B2/embodiment-5")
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
