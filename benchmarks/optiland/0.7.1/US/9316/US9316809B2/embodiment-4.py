"""US9316809B2/embodiment-4: miniature camera lens, 4 elements, 3.57 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.57 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.187, None),  # 1: stop
    (1.705, 0.987, (1.544, 55.9)),
    (-77.224, 0.294, None),
    (-1.86, 0.342, (1.65, 21.4)),
    (-1.633, 0.207, None),  # 5
    (-2.277, 0.462, (1.65, 21.4)),
    (8.608, 0.136, None),
    (1.278, 1.152, (1.544, 55.9)),
    (1.69, 0.6, None),
    (INF, 0.175, (1.517, 64.2)),  # 10
    (INF, 0.244, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5284, 1.5555e-02, 9.775e-02, -6.3546e-01, 2.0154e+00, -3.6192e+00, 3.3717e+00, -1.2859e+00),
    3: (-82.321, -7.679e-02, -1.8037e-01, 4.2528e-01, -1.0276e+00, 1.5471e+00, -1.2251e+00, 3.9146e-01),
    4: (-10.023, -9.4993e-02, -3.2447e-01, 9.4593e-01, -1.1306e+00, 9.905e-01, -6.7804e-01, 2.3177e-01),
    5: (-20.154, 9.6516e-02, -1.8855e-01, -1.1584e-02, 8.4592e-01, -1.1696e+00, 6.5693e-01, -1.3372e-01),
    6: (-53.05, 4.4672e-01, -1.0158e+00, 1.3693e+00, -1.1979e+00, 6.0287e-01, -1.4062e-01, 5.3058e-03),
    7: (-19.32, -1.7514e-02, -2.1604e-02, 3.7506e-02, -4.1191e-02, 2.3609e-02, -6.5424e-03, 6.8712e-04),
    8: (-7.7346, -1.3867e-01, 8.2564e-02, -6.5904e-02, 3.6469e-02, -1.0566e-02, 1.5115e-03, -8.5167e-05),
    9: (-4.8589, -6.0893e-02, 2.1397e-02, -6.8009e-03, 9.2734e-04, 4.8994e-05, -2.707e-05, 2.0278e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316809B2/embodiment-4")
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
