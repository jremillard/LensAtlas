"""US9733456B1/embodiment-2: miniature camera lens, 6 elements, 5.709 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.709 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.033, None),  # 1: stop
    (7.910352538, 0.481, (1.545, 55.96)),
    (27.01643465, 0.0, None),
    (INF, 0.211, None),
    (-72.15945376, 0.829, (1.545, 55.96)),  # 5
    (-4.010253806, 0.115, None),
    (37.80791758, 0.375, (1.642, 22.46)),
    (5.482835555, 0.473, None),
    (5.294660386, 0.566, (1.545, 55.96)),
    (5.365487396, 0.702, None),  # 10
    (-4.11794784, 1.6, (1.545, 55.96)),
    (-1.976603172, 0.1, None),
    (3.20744336, 1.203, (1.642, 22.46)),
    (1.840463183, 1.17, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-63.14185, 5.573828e-03, -2.800441e-02, 3.199662e-02, -2.718586e-02, 1.34222e-02, -3.526796e-03, 3.876715e-04, 1.181656e-09),
    3: (0.0, -2.906184e-02, 7.162475e-04, -6.177941e-03, 7.540955e-03, -4.103967e-03, 1.184143e-03, -1.355111e-04, 0.0),
    5: (0.0, -1.763067e-02, -3.670909e-03, 2.960079e-03, -2.893908e-04, -1.609334e-06, 0.0, 0.0, 0.0),
    6: (0.0, 1.473728e-02, -1.888445e-02, 7.746903e-03, -1.780831e-03, 1.676503e-04, 0.0, 0.0, 0.0),
    7: (0.0, 5.809526e-03, -9.2941e-03, 6.49896e-04, 7.779914e-04, -4.288619e-04, 9.543917e-05, -7.742665e-06, 0.0),
    8: (-12.4576, -7.604281e-03, 5.15893e-03, -3.48077e-03, 1.074855e-03, -1.887093e-04, 1.877021e-05, -8.255679e-07, 0.0),
    9: (0.0, -2.80976e-02, -7.731945e-04, 9.418899e-04, -2.96295e-04, 5.861823e-05, -5.154117e-06, 1.50193e-07, 0.0),
    10: (0.0, -1.003275e-02, -5.59471e-03, 2.648098e-03, -7.471522e-04, 1.355148e-04, -1.483165e-05, 6.861556e-07, 0.0),
    11: (-3.468159, 7.91214e-03, -5.257127e-04, -8.536294e-04, 3.343851e-04, -4.269544e-05, 2.78971e-07, 1.638682e-07, 0.0),
    12: (-1.5715, 3.033316e-03, -4.785759e-03, 1.201304e-03, -2.040764e-04, 2.345622e-05, -1.431553e-06, 3.898696e-08, 0.0),
    13: (-2.487409, -4.244811e-03, -4.164566e-03, 1.082009e-03, -1.314445e-04, 8.65887e-06, -2.979699e-07, 4.175172e-09, 0.0),
    14: (-0.9371914, -3.990659e-02, 4.129612e-03, -3.085403e-04, 1.460658e-05, -4.216616e-07, 6.751598e-09, -4.638314e-11, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733456B1/embodiment-2")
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
