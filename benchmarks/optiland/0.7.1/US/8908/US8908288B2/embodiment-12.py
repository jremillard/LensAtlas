"""US8908288B2/embodiment-12: miniature camera lens, 5 elements, 3.92 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.92 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-9.375, 0.35, (1.722, 29.2)),  # 1
    (-8.175, 0.161, None),
    (INF, -0.001, None),  # 3: stop
    (2.208, 0.582, (1.544, 55.9)),
    (-2.925, 0.142, None),  # 5
    (-2.874, 0.25, (1.64, 23.3)),
    (-33.842, 0.946, None),
    (-5.785, 0.74, (1.583, 30.2)),
    (-1.977, 0.73, None),
    (-2.264, 0.35, (1.583, 30.2)),  # 10
    (3.565, 0.25, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.202, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-50.0, -7.8118e-02, 3.2521e-02, 1.8003e-02, -2.6039e-02, 8.6328e-03),
    2: (-50.0, -9.2364e-02, 1.099e-01, -3.3659e-02, -3.2487e-02, 3.6151e-02),
    4: (2.5041, -6.9291e-02, 7.7555e-02, -1.2889e-01, 8.7358e-02, -6.0302e-02),
    5: (3.5959, -5.3351e-02, 1.7529e-02, 1.6023e-02, -4.2022e-04, -1.9391e-02),
    6: (-5.909, -1.0018e-01, 6.7463e-02, 4.8553e-02, -9.0847e-02, 6.0675e-02),
    7: (-50.0, -1.7728e-02, 3.0607e-02, 1.2728e-02, -3.5726e-02, 2.269e-02),
    8: (3.752, -6.3044e-02, -1.6549e-02, -8.6479e-02, 6.1783e-02, -2.5086e-02),
    9: (-5.7248, -6.3202e-02, -1.7748e-02, 7.6831e-04, -5.9093e-03, 3.779e-03),
    10: (0.39335, -2.8408e-02, -3.4524e-02, 8.6163e-03, 7.8187e-03, -2.3198e-03),
    11: (-4.0629, -8.0276e-02, 1.8277e-02, -4.0652e-03, 6.6964e-04, -5.6074e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8908288B2/embodiment-12")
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
