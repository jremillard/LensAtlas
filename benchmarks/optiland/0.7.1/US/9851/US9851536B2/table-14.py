"""US9851536B2/table-14: miniature camera lens, 7 elements, 9.567 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.567 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.788559965, 0.728, (1.565, 58)),  # 1
    (121.5515646, 0.108, None),
    (INF, 0.425, None),  # 3: stop
    (6.563453471, 0.353, (1.65, 21.4)),
    (4.140212814, 0.686, None),  # 5
    (-15.64535928, 1.318, (1.565, 58)),
    (-9.560449295, 0.449, None),
    (-26.50102493, 0.681, (1.565, 58)),
    (-8.448471717, 1.275, None),
    (-2.3703115, 0.458, (1.65, 21.4)),  # 10
    (-3.154082475, 0.26, None),
    (6.350358479, 1.224, (1.583, 30.2)),
    (-19.33348548, 1.128, None),
    (-5.556630688, 1.387, (1.583, 30.2)),
    (9.81809086, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.421, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.541451, 1.054197e-02, -1.095839e-03, 1.59304e-04, -1.021325e-05, 5.847968e-06, -2.275257e-06, 2.721299e-07),
    2: (50.0, 1.458164e-04, 4.265172e-04, -1.125463e-04, -6.667591e-07, 2.186462e-05, -8.495319e-06, 1.040794e-06),
    4: (-50.0, 7.218547e-03, -8.070234e-03, 4.485382e-03, -1.623724e-03, 3.553178e-04, -3.942184e-05, 1.370809e-06),
    5: (-1.25586, -1.329818e-02, 2.322558e-03, -2.002043e-04, -5.60975e-05, 2.358188e-05, -1.810874e-06, -1.298768e-07),
    6: (34.3878, -3.083862e-03, -1.147034e-04, -1.578306e-04, 5.57374e-05, -1.417555e-05, 1.976971e-06, -1.119901e-07),
    7: (10.37012, -4.374156e-03, -8.820916e-04, 7.109484e-04, -2.462473e-04, 4.756165e-05, -4.611415e-06, 1.685553e-07),
    8: (50.0, -6.951863e-03, -2.543939e-03, 1.290083e-03, -3.645877e-04, 5.753038e-05, -4.62921e-06, 1.516391e-07),
    9: (5.330959, -8.044999e-04, -3.038872e-03, 1.141016e-03, -2.772937e-04, 3.833665e-05, -2.807598e-06, 9.023221e-08),
    10: (-1.196341, 4.578808e-02, -1.803425e-02, 4.834947e-03, -8.645702e-04, 9.332471e-05, -5.374714e-06, 1.260842e-07),
    11: (-0.6824307, 2.909557e-02, -1.00939e-02, 2.420551e-03, -3.797089e-04, 3.611415e-05, -1.83153e-06, 3.774371e-08),
    12: (-6.404575, -1.322926e-02, 3.112061e-03, -5.106637e-04, 4.934527e-05, -3.220971e-06, 1.291317e-07, -2.3608e-09),
    13: (14.8485, -6.285271e-03, 2.449247e-03, -3.348453e-04, 2.166639e-05, -7.315875e-07, 1.259274e-08, -9.081864e-11),
    14: (-0.05580928, -5.164617e-03, 1.520939e-03, -1.839025e-04, 1.337651e-05, -5.527936e-07, 1.203746e-08, -1.079155e-10),
    15: (-0.2903132, -5.610506e-03, 4.474495e-04, -3.49129e-05, 1.753545e-06, -5.231885e-08, 8.361821e-10, -5.517533e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9851536B2/table-14")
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
