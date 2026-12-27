"""US10678025B2/embodiment-5: wide-angle lens, 7 elements, 3.15 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.15 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.464, 0.622, (1.534, 55.9)),  # 1
    (-14.627, 0.066, None),
    (1.834, 0.299, (1.669, 19.5)),
    (1.686, 0.235, None),
    (INF, 0.061, None),  # 5: stop
    (47.28, 0.82, (1.583, 46.5)),
    (-1.436, 0.03, None),
    (-4.993, 0.284, (1.66, 20.4)),
    (9.867, 0.435, None),
    (-1.804, 0.715, (1.544, 56)),  # 10
    (-0.882, 0.03, None),
    (-4.25, 0.506, (1.544, 56)),
    (-3.881, 0.062, None),
    (2.529, 0.393, (1.544, 56)),
    (0.829, 0.65, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.388, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (20.0, 3.4658e-02, -1.2964e-02, 4.129e-03, -9.8403e-04, 1.0941e-04, -4.0772e-06, 0.0),
    2: (-38.715, 1.1104e-02, -4.2931e-03, 7.5626e-04, -1.2754e-04, 1.1067e-05, 0.0, 0.0),
    3: (-6.1214, 1.2808e-03, -1.1387e-01, 9.4609e-02, -2.3069e-02, 2.514e-03, 0.0, 0.0),
    4: (-4.7402, 9.9526e-03, -1.4542e-01, 1.4462e-01, -2.0996e-02, 0.0, 0.0, 0.0),
    6: (20.0, -5.9971e-02, -5.5027e-02, -2.3025e-02, -1.1837e-01, 0.0, 0.0, 0.0),
    7: (-1.0873, -1.0054e-02, -9.8991e-02, -5.8742e-02, 1.7798e-01, -1.2254e-01, 0.0, 0.0),
    8: (-28.788, -7.4442e-02, -2.7387e-02, 3.6825e-02, 5.9613e-02, -7.1181e-02, 2.0199e-02, 0.0),
    9: (-32.289, -8.54e-02, 7.0604e-02, -5.4676e-02, 4.8414e-02, -2.2076e-02, 3.6557e-03, 0.0),
    10: (-3.506, -1.3677e-01, 1.3948e-01, -1.0704e-01, 1.226e-01, -7.4619e-02, 2.0821e-02, -2.2032e-03),
    11: (-4.1971, -2.6684e-01, 3.5492e-01, -3.4848e-01, 2.2794e-01, -8.1839e-02, 1.4979e-02, -1.1161e-03),
    12: (1.7579, 1.6541e-01, -4.0074e-02, -3.2035e-02, 2.8225e-02, -1.0108e-02, 1.755e-03, -1.1887e-04),
    13: (-38.16, 1.2658e-01, -5.0105e-02, 3.9126e-03, 1.975e-03, -6.8249e-04, 8.5882e-05, -3.9363e-06),
    14: (-4.9908, -4.1395e-02, -1.1943e-02, 8.3007e-03, -1.537e-03, 1.0319e-04, 3.2556e-07, -2.1165e-07),
    15: (-3.7276, -6.2549e-02, 2.2932e-02, -7.7292e-03, 1.736e-03, -2.1674e-04, 1.3634e-05, -3.3846e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10678025B2/embodiment-5")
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
