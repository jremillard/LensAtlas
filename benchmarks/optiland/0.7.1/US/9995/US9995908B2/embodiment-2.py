"""US9995908B2/embodiment-2: miniature camera lens, 4 elements, 3.14 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.14 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.161, None),  # 1: stop
    (1.627, 0.697, (1.518, 63.5)),
    (-125.0, 0.419, None),
    (-1.903, 0.295, (1.671, 19.5)),
    (-7.482, 0.21, None),  # 5
    (2.484, 0.561, (1.544, 55.9)),
    (-7.815, 0.319, None),
    (1.322, 0.462, (1.544, 55.9)),
    (0.884, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.389, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3469, -2.6351e-02, 3.3428e-01, -1.5029e+00, 3.0151e+00, -3.0551e+00, 1.1559e+00, 0.0),
    3: (-90.0, -1.3699e-01, 1.9127e-01, -1.128e+00, 2.1652e+00, -1.8457e+00, 5.6725e-01, 0.0),
    4: (-21.805, -7.9687e-01, 1.609e+00, -3.1379e+00, 5.3026e+00, -4.487e+00, 1.4006e+00, 0.0),
    5: (17.397, -4.6143e-01, 3.7186e-01, 6.0608e-01, -1.5225e+00, 1.6316e+00, -6.3627e-01, 0.0),
    6: (-7.0104, -8.133e-02, -2.5928e-01, 5.8881e-01, -5.9166e-01, 3.1501e-01, -8.8769e-02, 1.0569e-02),
    7: (4.8183, 9.8328e-02, -3.7387e-01, 4.5949e-01, -2.9239e-01, 1.051e-01, -2.0412e-02, 1.6389e-03),
    8: (-1.6858, -3.6835e-01, 2.08e-02, 1.0777e-01, -5.6345e-02, 1.2922e-02, -1.454e-03, 6.5045e-05),
    9: (-3.0085, -1.9833e-01, 8.6955e-02, -2.3498e-02, 2.8117e-03, 1.3861e-04, -6.3192e-05, 3.9113e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9995908B2/embodiment-2")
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
