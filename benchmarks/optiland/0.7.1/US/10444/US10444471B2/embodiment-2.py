"""US10444471B2/embodiment-2: miniature camera lens, 7 elements, 5.58 mm, f/1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.58 / 1.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.747, 0.281, (1.639, 23.3)),  # 1
    (5.404, 0.629, None),
    (INF, -0.542, None),  # 3: stop
    (2.191, 0.871, (1.534, 55.9)),
    (66.11, 0.066, None),  # 5
    (18.178, 0.28, (1.656, 21.3)),
    (2.567, 0.123, None),
    (3.431, 0.634, (1.582, 30.2)),
    (24.787, 0.199, None),
    (INF, 0.414, None),  # 10
    (82.769, 0.468, (1.584, 28.2)),
    (-17.07, 0.507, None),
    (-109.813, 0.778, (1.584, 28.2)),
    (16.367, 0.162, None),
    (3.199, 0.942, (1.511, 56.8)),  # 15
    (1.755, 0.42, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.489, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-55.116, 2.9188e-02, -3.0935e-02, 1.9629e-02, -5.9996e-03, 9.5201e-04, -6.5229e-05, 1.1948e-06),
    2: (-19.68, 8.0627e-03, -5.7373e-02, 6.9242e-02, -3.9415e-02, 1.313e-02, -2.4406e-03, 1.984e-04),
    4: (-1.0563, 1.745e-02, -6.6027e-02, 7.9662e-02, -4.8946e-02, 1.7276e-02, -3.3372e-03, 2.758e-04),
    5: (30.586, 1.0623e-01, -2.4218e-01, 2.5482e-01, -1.5424e-01, 5.5304e-02, -1.114e-02, 9.9249e-04),
    6: (35.816, 4.0053e-02, -1.72e-01, 2.3481e-01, -1.6539e-01, 6.5504e-02, -1.4095e-02, 1.3047e-03),
    7: (-2.6226, -5.6087e-02, 2.227e-02, 6.1433e-02, -7.9226e-02, 4.283e-02, -1.1486e-02, 1.2348e-03),
    8: (1.8775, -5.477e-02, 4.4775e-02, -3.6239e-02, 2.9436e-02, -1.5518e-02, 4.5254e-03, -5.4601e-04),
    9: (-25.755, -5.3171e-03, -2.6732e-03, 1.5974e-02, -2.3288e-02, 1.7875e-02, -6.6096e-03, 1.0187e-03),
    11: (-0.99586, -2.4281e-02, -2.538e-03, -1.4579e-02, 1.7861e-02, -1.1441e-02, 3.5908e-03, -4.4087e-04),
    12: (-1.0023, 3.628e-03, -4.8632e-02, 2.8955e-02, -9.3191e-03, 5.8322e-04, 4.1785e-04, -6.9502e-05),
    13: (-49.99, 6.7273e-02, -8.7112e-02, 4.5981e-02, -1.7179e-02, 3.6917e-03, -3.8862e-04, 1.5521e-05),
    14: (18.026, 1.4435e-02, -1.1622e-02, 2.4861e-03, -3.2974e-04, 2.7965e-05, -1.1637e-06, 1.0178e-08),
    15: (-2.3648, -1.438e-01, 5.4436e-02, -1.2164e-02, 1.6926e-03, -1.4266e-04, 6.678e-06, -1.3391e-07),
    16: (-6.8213, -3.692e-02, 7.9559e-03, -1.2208e-03, 1.1718e-04, -6.7088e-06, 2.0278e-07, -2.3949e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10444471B2/embodiment-2")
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
