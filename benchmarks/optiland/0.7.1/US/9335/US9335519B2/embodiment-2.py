"""US9335519B2/embodiment-2: miniature camera lens, 6 elements, 3.413 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.413 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.022515, None),  # 1: stop
    (4.24829, 0.642602, (1.585, 40.6)),
    (-18.1329, 0.670088, None),
    (-8.4625, 0.319658, (1.601, 23.3)),
    (3.52781, 0.07536, None),  # 5
    (3.6478, 0.900314, (1.565, 58)),
    (-53.6219, 0.277289, None),
    (-1.918, 0.862184, (1.565, 58)),
    (-2.09713, 0.05, None),
    (3.65405, 0.947617, (1.565, 58)),  # 10
    (-1.96828, 0.05, None),
    (0.97772, 0.3, (1.64, 23.3)),
    (0.57934, 1.00641, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.486298, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.85512, -1.09654e-03, -2.42392e-02, 1.6726e-02, -3.07911e-02, 0.0, 0.0),
    3: (33.075908, -5.01247e-02, -3.29618e-02, 6.72303e-03, -1.82157e-02, 0.0, 0.0),
    4: (49.837327, -8.75059e-02, -5.00079e-02, 1.48278e-02, -3.13209e-02, 0.0, 0.0),
    5: (-28.577922, -1.68243e-02, -5.87559e-03, 6.22816e-04, 2.91751e-05, 0.0, 0.0),
    6: (-29.256708, -1.90478e-02, 3.91565e-03, -4.83332e-04, -5.28454e-05, 0.0, 0.0),
    7: (50.0, -6.01034e-03, 4.15436e-03, 3.58898e-04, -6.94498e-04, 0.0, 0.0),
    8: (-4.538533, 3.77821e-02, 2.50879e-03, -1.6475e-03, -3.18088e-04, 4.19554e-06, -3.84531e-07),
    9: (-4.979675, -4.10811e-02, -1.45167e-03, 9.49143e-04, -3.6709e-05, 0.0, 0.0),
    10: (-0.240487, 7.38282e-03, -6.57414e-04, 4.5386e-04, -7.04502e-05, 7.89908e-06, -4.8128e-07),
    11: (-9.448272, 4.7984e-02, -2.83038e-03, 1.33374e-05, -1.42563e-05, 0.0, 0.0),
    12: (-3.396288, -2.90907e-02, -1.18895e-03, 6.70672e-04, -4.26366e-05, 0.0, 0.0),
    13: (-2.208444, -4.2129e-02, 5.38169e-03, -4.05937e-04, -1.89463e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335519B2/embodiment-2")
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
