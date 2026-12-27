"""US12591115B2/embodiment-3: wide-angle lens, 5 elements, 2.6 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 380.0
STOP = 1
EPD = 2.6 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.125, None),  # 1: stop
    (1.3737, 0.439, (1.545, 56.1)),
    (4.6361, 0.169, None),
    (INF, 0.133, None),
    (-8.3855, 0.362, (1.669, 19.5)),  # 5
    (34.498, 0.014, None),
    (INF, 0.07, None),
    (-4.272, 0.539, (1.544, 56)),
    (-4.9764, 0.051, None),
    (1.9587, 0.3, (1.544, 56)),  # 10
    (7.0959, 0.227, None),
    (0.68698, 0.326, (1.544, 56)),
    (0.53891, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.353, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0, -1.22465394e-01, 2.48579276e+00, -2.80449954e+01, 1.83895569e+02, -7.27770495e+02, 1.70340893e+03, -2.17278433e+03, 1.16270615e+03, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 3.06914955e-02, -2.97690131e+00, 4.66268302e+01, -4.65370574e+02, 2.84963825e+03, -1.07700465e+04, 2.43863071e+04, -3.02838686e+04, 1.58460978e+04, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.14534318e-02, -3.29708819e+00, 2.07019435e+01, -8.05413773e+01, 1.73756365e+02, -1.98952389e+02, 9.57534377e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 1.25829645e-01, -9.90797298e-01, 2.36244886e+00, -3.10484858e+00, 3.51015691e+00, -7.06581059e+00, 9.32918668e+00, -4.28658947e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 9.9363925e-02, 5.16105313e-01, -5.28868799e+00, 2.13552616e+01, -4.46556843e+01, 5.18048237e+01, -3.25146554e+01, 9.53425487e+00, -7.76250605e-01, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 1.87559884e-01, -4.21805199e+00, 1.68638141e+01, -4.20316062e+01, 7.28249014e+01, -8.78933444e+01, 7.2517607e+01, -3.88234252e+01, 1.20568596e+01, -1.63698945e+00, 0.0, 0.0, 0.0),
    10: (0.0, 7.38791096e-01, -2.91474434e+00, 8.3737938e+00, -1.98100366e+01, 3.29399563e+01, -3.73501552e+01, 2.90673658e+01, -1.56453885e+01, 5.81483041e+00, -1.46603103e+00, 2.39677866e-01, -2.29571742e-02, 9.7951635e-04),
    11: (0.0, -1.05922139e-02, 3.81195261e+00, -1.45277012e+01, 2.79973363e+01, -3.44516981e+01, 2.91960093e+01, -1.75650462e+01, 7.56418594e+00, -2.31293689e+00, 4.89530234e-01, -6.80775098e-02, 5.58849648e-03, -2.0498607e-04),
    12: (-1.01794, -1.47405155e+00, 1.97111502e+00, -2.20430151e+00, 1.40501325e+00, 1.22303996e-01, -1.01622091e+00, 8.98133316e-01, -4.35081895e-01, 1.33758428e-01, -2.68415786e-02, 3.42510087e-03, -2.53347012e-04, 8.29645591e-06),
    13: (-1.00015, -1.65995033e+00, 2.56429062e+00, -3.39606402e+00, 3.44142164e+00, -2.57011663e+00, 1.40231616e+00, -5.56191024e-01, 1.5903641e-01, -3.22815175e-02, 4.52084773e-03, -4.14202966e-04, 2.22941847e-05, -5.33373223e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12591115B2/embodiment-3")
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
