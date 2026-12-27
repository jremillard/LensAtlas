"""US9869844B2/embodiment-3: miniature camera lens, 5 elements, 2.955 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.955 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.203935, None),  # 1: stop
    (1.91018, 0.30986, (1.565, 54.5)),
    (4.36749, 0.297787, None),
    (-9.7561, 0.426002, (1.565, 58)),
    (-11.9708, 0.051096, None),  # 5
    (5.88369, 0.432453, (1.65, 21.4)),
    (-29.0947, 0.197573, None),
    (-2.13348, 1.413447, (1.565, 58)),
    (-0.76147, 0.05, None),
    (6.74245, 0.661254, (1.65, 21.4)),  # 10
    (0.84227, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.280045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.195575, 2.1098e-02, 1.87134e-02, 1.22986e-05, 6.62226e-03, 3.50952e-03, 2.93906e-08),
    3: (-11.082252, 3.84959e-02, -1.25369e-02, 2.65725e-02, -4.53835e-02, 2.9778e-02, -2.11407e-08),
    4: (-48.127628, -6.48227e-02, -4.71971e-02, 3.47244e-02, -1.14042e-01, -8.28942e-03, 5.82026e-09),
    5: (50.0, -4.28616e-01, 2.91525e-01, -2.09946e-01, 9.03901e-02, -6.6003e-02, 1.8077e-03),
    6: (-50.0, -3.64092e-01, 1.18029e-01, -1.41892e-01, -7.43997e-03, 1.32816e-01, -1.2271e-01),
    7: (50.0, -1.8808e-03, -5.46341e-02, 3.48135e-02, -3.17837e-02, 1.18334e-02, -3.72313e-04),
    8: (0.538566, 2.7634e-02, 1.28731e-01, -9.60141e-02, -1.7214e-02, 3.53436e-02, -8.1659e-03),
    9: (-3.220211, -9.65255e-02, 2.53395e-02, -3.80742e-03, -1.87618e-03, 3.11461e-04, 1.16729e-04),
    10: (10.666839, -9.31223e-03, -6.58766e-02, 4.6094e-02, -2.08689e-02, 5.08219e-03, -5.26831e-04),
    11: (-5.52109, -2.26589e-02, 9.41866e-04, 1.38497e-04, -3.2221e-05, -1.88603e-07, 1.52246e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9869844B2/embodiment-3")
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
