"""US11391919B2/embodiment-4: telephoto lens, 6 elements, 14.41 mm, f/3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 14.41 / 3.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.893, None),  # 1
    (2.929, 1.991, (1.534, 55.9)),
    (10.165, 0.152, None),
    (9.974, 0.26, (1.614, 26)),
    (5.188, 0.306, None),  # 5
    (INF, 0.076, None),  # 6: stop
    (16.7, 0.286, (1.584, 28.2)),
    (2.465, 0.067, None),
    (3.382, 1.178, (1.589, 61.3)),
    (-28.075, 1.029, None),  # 10
    (-7.821, 0.269, (1.544, 56)),
    (4.012, 0.158, None),
    (INF, -0.123, None),
    (3.876, 0.49, (1.639, 23.5)),
    (29.412, 2.0, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.328, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.3964, 1.8469e-03, 3.8575e-04, -1.5927e-06, -1.7113e-05, 1.2889e-05, -2.8035e-06, 2.534e-07),
    3: (24.603, 4.1573e-06, 1.0863e-02, -1.4996e-02, 9.453e-03, -3.2956e-03, 6.1049e-04, -4.7282e-05),
    4: (-71.929, 1.6962e-02, 6.8834e-03, -1.9376e-02, 1.479e-02, -5.4807e-03, 1.0039e-03, -7.4965e-05),
    5: (2.9741, 1.1836e-02, -3.7988e-04, -1.0858e-02, 1.0696e-02, -4.1197e-03, 7.6391e-04, -7.008e-05),
    7: (68.441, -2.1696e-02, 1.1176e-03, -5.2492e-03, 7.3149e-03, -3.9796e-03, 1.0659e-03, -1.2046e-04),
    8: (-0.49962, -2.8405e-02, 1.8874e-03, -4.2971e-03, 6.3493e-03, -4.2031e-03, 1.3024e-03, -1.5561e-04),
    11: (-14.045, 1.5932e-02, -8.3837e-02, 3.6545e-02, -1.0471e-02, 1.1362e-04, 1.197e-03, -2.4731e-04),
    12: (-59.655, 9.6634e-02, -1.2338e-01, 5.3004e-02, -2.034e-02, 1.0562e-02, -3.8136e-03, 5.5653e-04),
    14: (-43.082, 1.7711e-02, 2.7096e-03, -2.7206e-02, 3.1931e-02, -1.4678e-02, 2.924e-03, -1.9432e-04),
    15: (-10.049, -3.993e-02, 2.2726e-02, -1.1476e-02, 1.4154e-02, -6.4899e-03, 9.6032e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11391919B2/embodiment-4")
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
