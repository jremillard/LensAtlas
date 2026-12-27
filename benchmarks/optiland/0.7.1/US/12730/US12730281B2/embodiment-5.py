"""US12730281B2/embodiment-5: camera lens, 4 elements, 13.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 13.9 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.412, None),  # 1
    (6.0741, 1.169, (1.806, 40.7)),
    (-9.7181, 0.597, None),
    (-2.8207, 0.27, (1.566, 37.4)),
    (-10.7324, -0.05, None),  # 5
    (INF, 0.08, None),  # 6: stop
    (-60.0268, 0.286, (1.639, 23.5)),
    (5.9838, 0.409, None),
    (19.9184, 0.409, (1.544, 56)),
    (-8.2996, -0.088, None),  # 10
    (INF, 0.513, None),
    (INF, 14.18, (1.545, 56.1)),
    (INF, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.706, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-1.0317, 1.2712886e-04, 7.959731e-04, -4.2747457e-04, 1.0071956e-04, -9.4580508e-06, -5.0142196e-07, 1.6573905e-07, -9.4723767e-09, 0.0, 0.0, 0.0),
    3: (2.79505, 6.5869991e-03, 1.7045325e-03, -2.7927149e-03, 1.3792234e-03, -3.6607107e-04, 5.5334936e-05, -4.4938574e-06, 1.5233852e-07, 0.0, 0.0, 0.0),
    4: (-11.3526, 5.5432185e-02, -6.8979549e-02, 3.7094063e-02, -8.9051728e-03, -1.7583639e-04, 6.7383681e-04, -1.7897836e-04, 2.2322783e-05, -1.3441968e-06, 2.9089365e-08, 0.0),
    5: (0.0, 5.6011064e-02, -2.254095e-02, -6.011269e-02, 9.297099e-02, -6.3133043e-02, 2.4779679e-02, -5.9580872e-03, 8.6667411e-04, -7.0076214e-05, 2.4177775e-06, 0.0),
    7: (0.0, -7.5356487e-02, 1.455297e-01, -1.5050348e-01, 1.0013553e-01, -4.1814682e-02, 9.0346562e-03, 8.9450106e-05, -5.781316e-04, 1.4451083e-04, -1.5700625e-05, 6.6349217e-07),
    8: (0.14836, -6.0097462e-02, 8.5431726e-02, -4.7617383e-02, 2.6933888e-03, 1.1834679e-02, -7.8137472e-03, 2.53906e-03, -4.6078811e-04, 4.3263677e-05, -1.5572209e-06, 0.0),
    9: (0.0, -1.7526599e-02, -1.1700565e-02, 3.1611544e-02, -3.6008118e-02, 2.4043424e-02, -9.9479906e-03, 2.5081153e-03, -3.502387e-04, 2.0627032e-05, 0.0, 0.0),
    10: (0.0, 2.9620605e-03, -1.4413474e-02, 2.205501e-02, -2.1002172e-02, 1.2878685e-02, -5.0015807e-03, 1.1927649e-03, -1.5855362e-04, 8.9467372e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-5")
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
