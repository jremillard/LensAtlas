"""US9857561B2/table-9: miniature camera lens, 7 elements, 3.248 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.248 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (106.3263254, 2.295, (1.543, 56.5)),  # 1
    (7.120129833, 5.906, None),
    (-146.7308374, 1.412, (1.543, 56.5)),  # 3: stop
    (11.32477364, 2.569, None),
    (30.11161891, 18.98, (1.632, 23.4)),  # 5
    (-9.585628712, 0.0, None),
    (INF, 0.05, None),
    (18.49248294, 2.066, (1.565, 58)),
    (-13.00962306, 1.216, None),
    (-10.13780107, 1.177, (1.65, 21.4)),  # 10
    (5.204261908, 0.58, None),
    (6.397760886, 4.208, (1.565, 58)),
    (-13.60358116, 0.05, None),
    (9.462426273, 5.942, (1.565, 58)),
    (-123.6053182, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.252, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (28.99999, 1.911982e-06, -3.497523e-09, -5.807165e-11, -5.861436e-13, -2.140182e-15, 1.088228e-17),
    2: (-1.22062, -3.474434e-05, -7.763381e-08, -1.185978e-09, 8.418312e-11, -8.069878e-13, -6.585869e-16),
    3: (14.92081, -1.239544e-05, 3.599958e-07, 3.49566e-09, 1.069552e-11, -2.428615e-13, -7.460992e-16),
    4: (0.727266, 7.546142e-05, -1.368892e-06, 1.045112e-09, -8.865824e-10, 1.994382e-12, 3.63153e-14),
    5: (-23.30784, -7.535755e-05, -1.157937e-07, -2.856726e-08, 7.037913e-11, 1.989249e-13, 3.398687e-14),
    6: (-8.247128, -1.167971e-05, 3.311975e-06, -1.096927e-07, 1.683054e-09, 9.465366e-17, 4.775362e-22),
    8: (5.956768, 1.690514e-04, 4.959349e-06, 3.979264e-08, 1.623198e-09, -1.95159e-22, -9.101361e-23),
    9: (-17.96177, -9.342492e-05, 5.603267e-06, 2.950858e-07, -1.175744e-08, -2.118061e-20, 1.90019e-21),
    10: (-21.38431, -2.338298e-04, -3.210929e-06, 4.833176e-08, -1.491949e-08, 3.494907e-20, -5.007767e-22),
    11: (-6.35243, 1.792573e-04, -5.537633e-07, -7.122589e-08, -5.584394e-10, 3.384122e-20, 5.215787e-21),
    12: (-9.088776, 2.51673e-04, 2.175756e-06, 2.308455e-09, -5.784411e-10, 1.433833e-11, 1.978274e-21),
    13: (0.08378006, 7.635933e-05, -3.300156e-06, 2.334477e-08, 4.750751e-09, -1.955025e-11, 7.828035e-23),
    14: (0.3178347, -1.984382e-04, 1.767036e-06, 2.693405e-08, -7.700216e-10, -5.039607e-12, 1.802968e-22),
    15: (-50.0, 1.377769e-03, 1.188518e-05, 1.724741e-07, 1.98807e-08, 7.150825e-20, 4.631294e-21),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857561B2/table-9")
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
