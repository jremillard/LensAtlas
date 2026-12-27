"""US10073251B2/embodiment-4: miniature camera lens, 6 elements, 4.51 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.51 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.749, 0.91, (1.544, 55.9)),  # 1
    (-18.752, 0.038, None),
    (-6.702, 0.23, (1.66, 20.4)),
    (99.951, 0.352, None),
    (INF, 0.419, None),  # 5: stop
    (-131.575, 0.24, (1.66, 20.4)),
    (11.021, 0.182, None),
    (-3.368, 0.283, (1.66, 20.4)),
    (-3.632, 0.03, None),
    (1.415, 0.342, (1.584, 28.2)),  # 10
    (1.599, 0.446, None),
    (-7.662, 0.686, (1.584, 28.2)),
    (6.19, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.251, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.3187, -9.8001e-03, 2.9608e-02, -6.4149e-02, 6.2208e-02, -3.156e-02, 5.6074e-03, 0.0),
    2: (-36.955, -5.5363e-03, -5.3724e-03, -2.3741e-03, 5.6588e-03, -4.0519e-03, 9.3801e-04, 0.0),
    3: (-11.693, 4.4089e-02, -2.2122e-02, 8.1203e-03, 5.2103e-03, -2.5733e-03, 6.4582e-04, 0.0),
    4: (-90.0, 5.1098e-02, -3.9855e-02, 2.5319e-02, -6.7212e-03, 2.141e-04, 0.0, 0.0),
    6: (-16.805, -1.2752e-01, -6.6368e-02, 9.4965e-02, -4.0936e-02, 1.668e-02, 0.0, 0.0),
    7: (19.417, -5.8507e-02, -1.3631e-01, 6.6818e-03, 4.7638e-02, 4.8764e-03, 0.0, 0.0),
    8: (-52.306, 2.3102e-01, -2.3326e-01, 3.1077e-02, 6.8065e-03, -7.6064e-03, 0.0, 0.0),
    9: (-14.384, 2.507e-03, 1.5615e-01, -1.8698e-01, 8.5047e-02, -1.6536e-02, 8.7436e-04, 0.0),
    10: (-0.87006, -4.0754e-01, 3.1038e-01, -4.3012e-01, 3.6413e-01, -1.5432e-01, 3.1866e-02, -2.574e-03),
    11: (-0.71102, -1.4911e-01, -5.1824e-02, 8.3347e-02, -4.1361e-02, 9.4553e-03, -9.9585e-04, 3.9086e-05),
    12: (4.4524, -1.2314e-01, 1.5601e-01, -7.6144e-02, 1.9437e-02, -2.7945e-03, 2.1849e-04, -7.3264e-06),
    13: (-1.3381, -1.4648e-01, 8.4091e-02, -3.9037e-02, 1.2234e-02, -2.2638e-03, 2.1913e-04, -8.4861e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073251B2/embodiment-4")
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
