"""US11487089B2/embodiment-2: miniature camera lens, 5 elements, 3.6 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.6 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (2.213, 0.927, (1.545, 56.1)),
    (-6.325, 0.043, None),
    (INF, 0.002, None),
    (7.062, 0.213, (1.669, 19.4)),  # 5
    (2.667, 0.329, None),
    (3.427, 0.265, (1.624, 22.9)),
    (2.677, 0.397, None),
    (4.452, 0.436, (1.566, 37.4)),
    (-2.89, 0.53, None),  # 10
    (3.97, 0.372, (1.534, 55.9)),
    (1.029, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.267, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-9.3411, 4.135e-02, 1.4363e-01, -1.2221e+00, 3.8048e+00, -6.6163e+00, 6.0701e+00, -2.3027e+00, 0.0, 0.0),
    3: (33.001, -3.5538e-01, 1.3288e+00, -3.9122e+00, 6.9802e+00, -6.6404e+00, 2.8378e+00, -2.9414e-01, 0.0, 0.0),
    5: (-12.292, -3.8498e-01, 1.6934e+00, -4.7823e+00, 7.9582e+00, -6.7112e+00, 2.2314e+00, 0.0, 0.0, 0.0),
    6: (-9.3493, -1.4501e-01, 8.9531e-01, -2.3168e+00, 3.3073e+00, -2.351e+00, 6.6802e-01, 0.0, 0.0, 0.0),
    7: (-28.087, -4.0005e-01, 3.6965e-01, 9.1291e-01, -6.1272e+00, 1.5805e+01, -2.3199e+01, 1.9406e+01, -8.2951e+00, 1.3544e+00),
    8: (-24.482, -3.7175e-01, 3.9635e-01, -7.1517e-01, 1.7378e+00, -3.7952e+00, 5.5932e+00, -5.054e+00, 2.5237e+00, -5.2341e-01),
    9: (-8.8382, 6.8358e-02, -1.1897e-01, 1.0114e-01, -4.7243e-02, -4.375e-02, 7.2006e-02, -4.2214e-02, 1.1768e-02, -1.2678e-03),
    10: (-1.14152, 1.7732e-01, -5.5958e-02, 1.9406e-02, -4.3098e-02, 3.4891e-02, -1.3762e-02, 3.0236e-03, -3.5961e-04, 1.7998e-05),
    11: (-4.7794, -4.6912e-01, 4.4737e-01, -3.6259e-01, 2.1168e-01, -7.9589e-02, 1.8906e-02, -2.7609e-03, 2.2734e-04, -8.1088e-06),
    12: (-6.295, -2.0045e-01, 1.6765e-01, -1.0897e-01, 4.8969e-02, -1.4982e-02, 3.0539e-03, -3.971e-04, 2.9799e-05, -9.7859e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487089B2/embodiment-2")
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
