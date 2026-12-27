"""US12699252B2/embodiment-5: wide-angle lens, 5 elements, 1.22 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 450.0
STOP = 3
EPD = 1.22 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (-59.2978, 0.339, (1.545, 56.1)),  # 1
    (1.5708, 0.58, None),
    (INF, -0.018, None),  # 3: stop
    (1.74754, 0.48, (1.589, 61.2)),
    (-1.32175, -0.117, None),  # 5
    (INF, 0.147, None),
    (-5.3367, 0.2, (1.65, 21.8)),
    (2.71633, 0.097, None),
    (1.32332, 0.669, (1.544, 56)),
    (-0.79697, 0.289, None),  # 10
    (-1.26257, 0.241, (1.614, 25.6)),
    (1.59917, 0.15, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.223, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (0.0, 6.9790748e-01, -9.1771124e-01, 8.1863209e-01, 5.6857042e-01, -2.4300794e+00, 2.7804945e+00, -1.589429e+00, 3.7484204e-01, 0.0, 0.0, 0.0, 0.0),
    2: (-31.5362, 1.736673e+00, 9.8059729e+00, -1.8157605e+02, 1.5759946e+03, -7.7547099e+03, 2.2227725e+04, -3.3837891e+04, 2.0704067e+04, 0.0, 0.0, 0.0, 0.0),
    4: (-9.15387, 2.9064255e-01, -2.0976099e+00, 2.332608e+01, -3.2403625e+02, 2.6539393e+03, -1.2328606e+04, 2.194797e+04, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1.73864, 5.8815558e-02, -1.2397012e+01, 2.2303042e+02, -2.2341317e+03, 1.2266122e+04, -3.9247612e+04, 7.2747056e+04, -7.3557085e+04, 3.4044042e+04, 0.0, 0.0, 0.0),
    7: (37.3383, -1.5857784e+00, 1.181248e+01, -6.5347571e+01, 6.0837882e+01, 9.8693705e+02, -6.8489689e+03, 2.2448328e+04, -3.3950868e+04, 1.7389394e+04, 0.0, 0.0, 0.0),
    8: (-23.3135, -2.0289942e+00, 1.2882396e+01, -7.1216604e+01, 3.3950155e+02, -1.4378818e+03, 4.668585e+03, -9.9199968e+03, 1.2115758e+04, -6.3756862e+03, 0.0, 0.0, 0.0),
    9: (-26.0403, 3.1326188e-02, -1.4701076e+00, 1.0360655e+01, -4.6312206e+01, 1.3996604e+02, -3.0289296e+02, 4.2019016e+02, -3.0498418e+02, 8.214609e+01, 0.0, 0.0, 0.0),
    10: (-2.59087, 6.5144107e-01, -5.5491359e+00, 3.0719525e+01, -1.2050804e+02, 3.1280607e+02, -5.0987734e+02, 4.8638909e+02, -2.4042439e+02, 4.606786e+01, 0.0, 0.0, 0.0),
    11: (-2.57301, 7.2022105e-01, -7.4311785e+00, -1.1561914e+01, 2.7317036e+02, -1.338508e+03, 3.5690573e+03, -5.7797522e+03, 5.6668665e+03, -3.0930565e+03, 7.2048514e+02, 0.0, 0.0),
    12: (0.0, 7.4850105e-01, -1.154747e+01, 5.6568981e+01, -1.7555438e+02, 3.7593533e+02, -5.6937622e+02, 6.1285728e+02, -4.6480606e+02, 2.4238069e+02, -8.2616542e+01, 1.6560219e+01, -1.4795609e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12699252B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
