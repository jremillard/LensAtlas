"""US8514501B2/table-3: miniature camera lens, 5 elements, 2.98 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.98 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.52631, 0.415, (1.569, 71.3)),  # 1
    (-11.5008, -0.007, None),
    (INF, 0.115, None),  # 3: stop
    (-4.6479, 0.23, (1.64, 23.3)),
    (-10.8652, 0.308, None),  # 5
    (-7.0594, 0.232, (1.64, 23.3)),
    (6.5617, 0.196, None),
    (-2.6525, 0.709, (1.544, 55.9)),
    (-0.6729, 0.167, None),
    (28.9855, 0.37, (1.544, 55.9)),  # 10
    (0.81339, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.432, 3.15386e-01, -6.63323e-01, 9.30139e-01, -1.12399e+00, 2.99139e-01, 1.89625e-01, 0.0),
    2: (0.00000000000000116117, -4.67422e-02, -5.8286e-03, -4.07333e-01, 1.40894e+00, -2.4912e+00, 1.41639e+00, 0.0),
    4: (-0.0000000000000000343536, 8.75822e-02, -1.78534e-01, 9.52442e-01, -3.67121e+00, 5.14231e+00, -4.51671e+00, 0.0),
    5: (0.0, -6.45242e-02, -4.39164e-01, 1.28736e+00, -4.01661e+00, 2.92942e+00, -1.14527e+00, 0.0),
    6: (-0.00000000000000011189, -7.69888e-01, 6.62652e-01, -4.62168e+00, 1.12927e+01, -9.85909e+00, 0.0, 0.0),
    7: (-30.0, -4.87539e-01, 9.30713e-01, -3.2832e+00, 7.951e+00, -9.88916e+00, 6.7089e+00, -2.04553e+00),
    8: (-30.0, -2.29811e-01, 5.64587e-01, -1.22642e+00, 1.39849e+00, -5.29424e-01, -1.128e-01, 0.0),
    9: (-3.35559, -3.75257e-01, 4.86086e-01, -5.48381e-01, 4.28415e-01, -1.29982e-01, 0.0, 0.0),
    10: (0.0, -2.73248e-01, 1.52933e-01, -2.07499e-02, -3.71683e-02, 2.44296e-02, -4.34176e-03, 0.0),
    11: (-6.47886, -2.137e-01, 1.53245e-01, -8.78075e-02, 3.07795e-02, -6.22466e-03, 5.5855e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514501B2/table-3")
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
