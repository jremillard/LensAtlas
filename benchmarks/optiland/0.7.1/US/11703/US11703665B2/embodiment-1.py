"""US11703665B2/embodiment-1: wide-angle lens, 6 elements, 3.46 mm, f/1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.46 / 1.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.0793, 0.302, (1.545, 56.1)),  # 1
    (-7.2165, -0.03, None),
    (INF, 0.167, None),  # 3: stop
    (-5.1839, 0.388, (1.534, 56)),
    (-5.7547, -0.085, None),  # 5
    (INF, 0.23, None),
    (6.412, 0.412, (1.686, 18.4)),
    (5.5993, 0.639, None),
    (-3.7899, 0.994, (1.544, 56)),
    (-1.1953, 0.02, None),  # 10
    (3.4923, 0.35, (1.686, 18.4)),
    (2.3243, 0.514, None),
    (1.5298, 0.35, (1.587, 28.3)),
    (0.9214, 0.7, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.409, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-8.87904, -6.5284467e-02, 1.0805272e-02, -1.880642e-01, 4.1798363e-01, -5.1114657e-01, 3.5076036e-01, -9.6091438e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -1.5908463e-02, -2.790995e-01, 2.4921115e+00, -1.4186317e+01, 5.0595163e+01, -1.1520359e+02, 1.676376e+02, -1.5064896e+02, 7.611107e+01, -1.6519013e+01, 0.0, 0.0),
    4: (-90.0, 6.5136839e-03, 1.1497163e-01, -2.8446647e-01, 5.5278569e-01, -6.0926587e-01, 3.6180039e-01, -7.5285848e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-25.7531, -1.149479e-01, 5.4650562e-02, -1.6661018e-01, 5.4114506e-01, -1.2792547e+00, 1.7971212e+00, -1.3425464e+00, 4.2080626e-01, 0.0, 0.0, 0.0, 0.0),
    7: (27.8571, -2.3602913e-01, 4.9255068e-02, -2.6493445e-01, 6.5566438e-01, -1.138718e+00, 1.2482245e+00, -7.8405011e-01, 2.1231874e-01, 0.0, 0.0, 0.0, 0.0),
    8: (14.5433, -1.0069924e-01, -2.6753441e-02, 2.3728136e-02, -8.5906157e-03, 1.9165233e-04, -2.4514088e-03, 1.6829821e-03, -2.7931099e-04, 0.0, 0.0, 0.0, 0.0),
    9: (-4.6929, -2.7870987e-02, 1.259805e-01, -2.4373689e-01, 3.1078992e-01, -2.6674783e-01, 1.5124401e-01, -5.4068298e-02, 1.0952613e-02, -9.4864882e-04, 0.0, 0.0, 0.0),
    10: (-2.01317, 4.8167208e-02, -1.5705668e-01, 2.4845839e-01, -2.978784e-01, 2.6109617e-01, -1.5992053e-01, 6.612318e-02, -1.7442574e-02, 2.629881e-03, -1.7105258e-04, 0.0, 0.0),
    11: (-7.93041, 1.1377969e-01, -1.3849039e-01, 1.2252236e-01, -9.4955906e-02, 5.9447223e-02, -2.870304e-02, 1.0161384e-02, -2.5141961e-03, 4.147386e-04, -4.2923282e-05, 2.5005763e-06, -6.21995e-08),
    12: (-10.0692, 1.3769562e-01, -1.6124183e-01, 1.3153943e-01, -7.977841e-02, 3.3474898e-02, -9.6419659e-03, 1.9148135e-03, -2.6131081e-04, 2.4036582e-05, -1.4224087e-06, 4.8849228e-08, -7.3910306e-10),
    13: (-1.04545, -1.4675167e-01, -6.3425776e-02, 1.2119546e-01, -8.0039259e-02, 3.0471639e-02, -7.4057538e-03, 1.1998839e-03, -1.3153812e-04, 9.6613969e-06, -4.5620394e-07, 1.2532439e-08, -1.5236409e-10),
    14: (-1.02209, -3.2997398e-01, 1.5312753e-01, -4.8181617e-02, 8.2939024e-03, -2.2473044e-04, -2.3196174e-04, 5.8452869e-05, -7.5264188e-06, 5.9529131e-07, -2.9133004e-08, 8.117758e-10, -9.8605234e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11703665B2/embodiment-1")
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
