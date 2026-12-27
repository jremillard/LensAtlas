"""US9488807B2/embodiment-2: miniature camera lens, 5 elements, 5.73 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.73 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.78, None),  # 1: stop
    (2.414, 1.218, (1.537, 55.9)),
    (4.444, 0.179, None),
    (2.372, 0.4, (1.614, 23.4)),
    (2.393, 0.769, None),  # 5
    (-47.722, 1.703, (1.537, 55.9)),
    (-81.015, 0.195, None),
    (4.733, 0.867, (1.523, 55.8)),
    (-2.389, 0.265, None),
    (-4.043, 0.362, (1.549, 42)),  # 10
    (2.174, 0.6, None),
    (INF, 0.175, (1.51, 64.2)),
    (INF, 0.411, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.1732, 1.9717e-02, -6.8488e-04, 4.4767e-04, 2.8543e-04, -2.8849e-04, 9.8592e-05, -1.2055e-05),
    3: (4.5352, -6.0714e-02, 2.5679e-02, -9.7543e-03, 1.8429e-03, -1.0381e-04, -3.5083e-05, 3.532e-07),
    4: (-3.5542, -4.5799e-02, -1.3145e-03, 1.6778e-02, -1.379e-02, 6.1676e-03, -1.5112e-03, 1.5313e-04),
    5: (-15.008, 9.9174e-02, -1.4082e-01, 1.4351e-01, -9.8453e-02, 4.418e-02, -1.1423e-02, 1.3103e-03),
    6: (-90.0, -1.8403e-02, 1.1632e-03, -4.0807e-03, 2.8547e-03, -1.0254e-03, 1.6669e-04, 3.892e-06),
    7: (90.0, -4.6862e-02, 3.7352e-03, -5.814e-03, 5.3692e-03, -1.97e-03, 3.4653e-04, -2.3484e-05),
    8: (-39.089, 2.8906e-02, -2.3029e-02, 6.3483e-03, -2.8273e-03, 8.6881e-04, -1.1667e-04, 5.5606e-06),
    9: (-16.377, 3.3787e-02, 1.1964e-02, -1.4015e-02, 4.567e-03, -7.3152e-04, 5.9359e-05, -1.9599e-06),
    10: (-82.829, -6.294e-02, 1.8835e-02, 4.2756e-04, -9.75e-04, 1.8173e-04, -1.4554e-05, 4.4832e-07),
    11: (-0.51965, -1.251e-01, 4.4616e-02, -1.2571e-02, 2.3599e-03, -2.7962e-04, 1.8704e-05, -5.4183e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488807B2/embodiment-2")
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
