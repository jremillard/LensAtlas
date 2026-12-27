"""US9709776B2/embodiment-6: camera lens, 6 elements, 10.29 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.29 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.7, None),  # 1: stop
    (2.969, 1.573, (1.535, 55.8)),
    (36.121, 0.262, None),
    (17.158, 0.27, (1.639, 23.3)),
    (4.349, 0.715, None),  # 5
    (84.911, 0.633, (1.53, 55.8)),
    (30.928, 0.854, None),
    (21.778, 0.958, (1.53, 55.8)),
    (-14.185, 2.428, None),
    (43.652, 0.894, (1.53, 55.8)),  # 10
    (3.358, 0.218, None),
    (33.517, 1.189, (1.639, 23.3)),
    (-16.204, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.281, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.074986, 1.1651e-03, -1.8684e-04, 4.382e-04, -1.1942e-04, 1.8372e-05, 0.0, 0.0),
    3: (90.0, -2.3906e-03, 9.571e-05, 6.2465e-03, -3.8193e-03, 1.0129e-03, -1.0708e-04, 0.0),
    4: (83.391, -2.2896e-02, 1.6533e-02, 3.772e-03, -6.3869e-03, 2.026e-03, -2.4115e-04, 0.0),
    5: (-2.9661, -1.1158e-02, 2.1756e-02, -2.3316e-03, -1.5179e-03, 2.3921e-04, 0.0, 0.0),
    6: (-90.0, -4.9618e-03, 5.7146e-03, 4.0341e-03, -2.6169e-03, 6.3931e-04, -6.523e-05, 0.0),
    7: (85.447, 3.5629e-04, 4.2327e-03, 2.1346e-03, -1.4028e-03, 3.5252e-04, -3.3367e-05, 0.0),
    8: (-28.282, 3.9064e-04, 1.1892e-03, -6.9347e-05, 1.2647e-06, 0.0, 0.0, 0.0),
    9: (30.78, -1.8265e-03, 2.8991e-04, 5.112e-05, -2.1167e-07, 0.0, 0.0, 0.0),
    10: (-80.856, -3.0613e-02, -3.3756e-03, 2.3475e-03, -3.9401e-04, 1.6791e-05, 2.8211e-06, -2.7409e-07),
    11: (-0.09033, -4.2786e-02, 3.1872e-03, 9.7461e-04, -3.1169e-04, 3.7566e-05, -2.141e-06, 4.697e-08),
    12: (-55.11, -1.0456e-02, 7.0995e-03, -1.4845e-03, 1.6146e-04, -9.8693e-06, 3.4418e-07, -6.6109e-09),
    13: (6.2595, -1.3095e-03, 4.3723e-03, -9.4105e-04, 9.3942e-05, -4.9655e-06, 1.4599e-07, -2.8962e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9709776B2/embodiment-6")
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
