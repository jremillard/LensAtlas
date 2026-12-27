"""US8743483B2/embodiment-7: miniature camera lens, 6 elements, 3.63 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.63 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.736, 0.25, (1.64, 23.3)),  # 1
    (1.267, 0.04, None),
    (1.389, 0.537, (1.544, 55.9)),
    (-39.445, 0.01, None),
    (INF, 0.77, None),  # 5: stop
    (-2.252, 0.255, (1.64, 23.3)),
    (-6.076, 0.111, None),
    (2.059, 0.312, (1.64, 23.3)),
    (2.985, 0.224, None),
    (-6.572, 0.38, (1.544, 55.9)),  # 10
    (-1.356, 0.068, None),
    (2.378, 0.449, (1.544, 55.9)),
    (0.813, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.453, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.4583, -5.0676e-02, -2.1357e-02, 4.1593e-02, -9.2223e-02, 8.1211e-02, -2.3612e-02, 0.0),
    2: (-1.0, -1.7655e-01, 1.0766e-03, 1.1318e-01, -2.344e-01, 2.5916e-01, -1.0098e-01, 0.0),
    3: (-2.1102, -2.1804e-02, 2.8811e-02, 7.0336e-04, 2.9766e-02, -4.8129e-03, 0.0, 0.0),
    4: (-100.0, -2.3117e-02, 4.2787e-02, -1.0597e-01, 1.3272e-01, -5.6427e-02, 0.0, 0.0),
    6: (3.6969, -3.7784e-02, -5.1217e-02, -1.6249e-01, 6.5155e-01, -5.3041e-01, 1.51e-01, 0.0),
    7: (14.318, -1.276e-01, -1.7491e-01, 2.5528e-01, -6.5006e-02, 1.5098e-02, -8.8502e-03, 0.0),
    8: (-1.8822, -4.7896e-02, -1.7724e-01, 1.2932e-01, -1.1913e-02, -1.7643e-02, 4.2603e-03, 0.0),
    9: (-19.986, 1.6464e-01, -3.4609e-01, 1.8473e-01, 4.106e-03, -4.0473e-02, 1.437e-02, -1.6034e-03),
    10: (-21.565, 3.6116e-01, -3.5004e-01, 1.3329e-01, -1.4155e-02, -7.4782e-03, 2.8094e-03, -2.8441e-04),
    11: (-3.8835, 4.1121e-01, -2.7196e-01, 7.9963e-02, -8.1629e-03, -1.1119e-03, 3.0167e-04, -1.6895e-05),
    12: (-20.44, -1.7947e-01, 5.5812e-02, 1.8734e-02, -1.476e-02, 3.436e-03, -3.5187e-04, 1.3353e-05),
    13: (-5.1068, -1.6299e-01, 9.4978e-02, -4.0506e-02, 1.0994e-02, -1.8348e-03, 1.7442e-04, -7.2209e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743483B2/embodiment-7")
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
