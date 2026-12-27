"""US10175458B2/embodiment-5: miniature camera lens, 5 elements, 8.81 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.81 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.655, None),  # 1: stop
    (2.114, 1.384, (1.545, 56.1)),
    (-49.725, 0.241, None),
    (-2.899, 0.4, (1.639, 23.3)),
    (-12.733, 0.249, None),  # 5
    (3.247, 0.39, (1.544, 56)),
    (2.167, 0.217, None),
    (-8.258, 0.5, (1.66, 20.4)),
    (-3.78, 0.486, None),
    (-4.626, 0.4, (1.639, 23.3)),  # 10
    (-13.69, 0.2, None),
    (INF, 4.0, (1.517, 64.2)),
    (INF, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.491, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.8238e-03, 6.9578e-04, -4.5453e-04, 2.0618e-05, -2.0054e-06, 0.0),
    3: (0.0, 7.5348e-03, 1.1869e-02, -3.2647e-02, 2.0423e-02, -4.0623e-03, 0.0),
    4: (0.0, 2.4225e-01, -2.042e-01, 8.361e-02, -8.2469e-03, -2.1723e-03, 0.0),
    5: (0.0, 3.3905e-01, -3.1857e-01, 1.5638e-01, -2.964e-02, 5.2027e-05, 0.0),
    6: (0.0, 4.4463e-02, -2.8814e-01, 2.3687e-01, -1.4546e-01, 7.732e-02, -1.7154e-02),
    7: (0.0, -5.351e-02, -1.0991e-01, 2.2055e-03, 9.6551e-02, -7.3826e-02, 2.2575e-02),
    8: (0.0, 1.1535e-01, -1.8694e-02, -6.332e-03, 9.1838e-03, -7.7795e-03, 2.5949e-03),
    9: (0.0, 6.2763e-02, 1.6831e-02, -2.0014e-03, 3.4418e-02, -3.4516e-02, 8.6862e-03),
    10: (0.0, -1.002e-01, 1.6433e-02, 1.0384e-02, -2.0554e-02, 1.5956e-02, -3.4514e-03),
    11: (0.0, -8.6628e-02, 3.0927e-02, -1.6455e-02, 7.6343e-03, -2.1476e-03, 2.8927e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175458B2/embodiment-5")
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
