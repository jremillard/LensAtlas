"""US10656383B2/embodiment-2: wide-angle lens, 6 elements, 2.73 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.73 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.965, 0.335, (1.545, 56)),  # 1
    (-3.293, 0.03, None),
    (1.739, 0.364, (1.584, 28.2)),
    (2.103, 0.179, None),
    (INF, 0.069, None),  # 5: stop
    (-36.832, 0.817, (1.544, 55.9)),
    (-1.597, 0.242, None),
    (-2.484, 0.302, (1.66, 20.4)),
    (-40.059, 0.248, None),
    (-8.482, 1.172, (1.544, 55.9)),  # 10
    (-0.899, 0.038, None),
    (3.193, 0.675, (1.544, 55.9)),
    (0.772, 0.68, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.244, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-27.135, 1.1654e-01, -8.3571e-02, 5.71e-02, -2.3403e-02, 5.2354e-03, -5.0977e-04, 0.0),
    2: (-49.547, 9.4912e-02, -7.7272e-02, 8.2441e-02, -5.3583e-02, 1.6955e-02, -2.0899e-03, 0.0),
    3: (-1.1055, -7.5265e-02, -7.8085e-02, 2.9768e-01, -3.9979e-01, 2.4109e-01, -4.4463e-02, 0.0),
    4: (-2.7397, -1.2872e-01, 3.0995e-01, -6.2521e-01, 1.6073e+00, -2.7079e+00, 2.1199e+00, 0.0),
    6: (-77.996, -6.8293e-02, 2.9485e-01, -1.8574e+00, 5.2818e+00, -7.7505e+00, 4.2103e+00, 0.0),
    7: (-0.60856, -1.3257e-01, -7.7731e-02, 1.4341e-01, 9.98e-02, -9.0812e-01, 1.1726e+00, -5.1471e-01),
    8: (2.9366, -3.5257e-01, 2.1316e-01, -1.5847e-01, 6.8116e-02, 3.4357e-01, -3.5701e-01, 1.0063e-01),
    9: (-64.51, -2.1647e-01, 1.5882e-01, -1.7236e-01, 1.3976e-01, -2.4488e-02, -1.4613e-02, 4.8101e-03),
    10: (4.1392, 4.6435e-02, -6.2337e-03, -8.9147e-02, 9.7653e-02, -4.2594e-02, 8.6987e-03, -6.9424e-04),
    11: (-3.7243, -1.3119e-01, 1.3223e-01, -8.7036e-02, 3.0869e-02, -4.7603e-03, 2.5173e-04, -4.3033e-06),
    12: (-6.5754, -8.7826e-02, 4.0483e-02, -3.4784e-02, 1.9022e-02, -5.4488e-03, 7.7545e-04, -4.3258e-05),
    13: (-4.0572, -3.6895e-02, 7.2213e-03, -1.1731e-03, 1.6084e-04, -1.9497e-05, 1.5164e-06, -4.856e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656383B2/embodiment-2")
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
