"""US8842375B1/embodiment-2: miniature camera lens, 5 elements, 3.79 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.79 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.308, None),  # 1: stop
    (1.568, 0.504, (1.544, 55.9)),
    (4.312, 0.28, None),
    (3.692, 0.24, (1.64, 23.3)),
    (2.018, 0.186, None),  # 5
    (11.621, 0.564, (1.544, 55.9)),
    (-2.129, 0.325, None),
    (-0.872, 0.35, (1.64, 23.3)),
    (-1.276, 0.07, None),
    (2.029, 1.032, (1.535, 56.3)),  # 10
    (1.629, 0.421, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.65, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.6885, 1.2861e-01, -1.7702e-02, 1.7975e-02, -1.717e-02, 6.1575e-02, -4.7702e-02, 0.0),
    3: (-1.0, -1.7103e-02, -2.4359e-02, 1.2102e-01, -2.6403e-01, 2.6879e-01, -1.5444e-01, 0.0),
    4: (-67.669, -9.6841e-02, -1.4227e-01, 1.558e-02, 2.3174e-01, -4.0494e-01, 1.7182e-01, 0.0),
    5: (2.4248, -2.5451e-01, 2.3958e-01, -4.9091e-01, 6.4588e-01, -5.1095e-01, 1.5604e-01, 0.0),
    6: (-71.271, -1.7605e-02, 1.0979e-02, 1.0634e-01, -9.9829e-02, 2.668e-02, 0.0, 0.0),
    7: (-2.9331, -3.0415e-02, -2.0334e-01, 3.7203e-01, -1.6032e-01, 1.8613e-02, 0.0, 0.0),
    8: (-3.9387, 4.393e-02, -9.3842e-01, 1.9744e+00, -1.6529e+00, 6.5448e-01, -1.0279e-01, 0.0),
    9: (-6.449, -2.9246e-01, 7.6629e-02, 1.877e-01, -1.232e-01, 2.7203e-02, -2.0698e-03, 0.0),
    10: (-5.4019, -4.5904e-01, 3.7501e-01, -2.112e-01, 6.7326e-02, -8.1545e-03, -3.7682e-04, 1.0547e-04),
    11: (-0.58405, -2.3302e-01, 1.1282e-01, -4.6886e-02, 1.3063e-02, -2.3281e-03, 2.3657e-04, -1.0569e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8842375B1/embodiment-2")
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
