"""US11079570B2/embodiment-2: miniature camera lens, 5 elements, 6.01 mm, f/1.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10000.0
STOP = 1
EPD = 6.01 / 1.34

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.8, None),  # 1: stop
    (2.647, 1.634, (1.531, 56)),
    (5.188, 0.416, None),
    (2.104, 0.392, (1.627, 19.4)),
    (2.212, 0.567, None),  # 5
    (INF, 0.178, None),
    (4.724, 0.33, (1.498, 56.8)),
    (3.548, 0.513, None),
    (15.937, 1.033, (1.498, 56.8)),
    (-1.609, 0.264, None),  # 10
    (-3.173, 0.25, (1.521, 55.9)),
    (2.465, 0.5, None),
    (INF, 0.21, (1.501, 64.2)),
    (INF, 0.693, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.4002, 2.3591e-02, -1.0747e-03, -1.6217e-03, 8.7815e-04, -2.253e-04, 2.8153e-05, -1.5066e-06),
    3: (2.771, -2.8244e-02, 5.0777e-03, -2.6083e-03, 7.4857e-04, -1.4095e-04, 1.6233e-05, -8.984e-07),
    4: (-1.7813, -1.9213e-02, 8.5563e-03, -9.3615e-03, 3.3539e-03, -5.9355e-04, 1.0713e-04, -9.7015e-06),
    5: (-9.3511, 8.4176e-02, -7.8887e-02, 7.252e-02, -5.4731e-02, 2.619e-02, -6.8062e-03, 7.5287e-04),
    7: (-39.58, -4.1305e-02, -7.2821e-03, 9.4984e-03, -5.6667e-03, 2.4907e-03, -8.8716e-04, 1.2735e-04),
    8: (-41.631, 4.9313e-03, -7.944e-02, 7.3015e-02, -4.4961e-02, 1.7378e-02, -3.8474e-03, 3.6685e-04),
    9: (-19.77, -2.2273e-02, 2.4805e-02, -3.3654e-02, 1.9911e-02, -7.086e-03, 1.2344e-03, -7.3995e-05),
    10: (-6.4632, 3.9723e-02, -2.2146e-02, 1.6808e-02, -6.9767e-03, 1.4117e-03, -1.3788e-04, 5.2646e-06),
    11: (-56.574, -2.0009e-02, 3.0556e-03, 3.9856e-03, -1.559e-03, 2.3065e-04, -1.5488e-05, 3.9506e-07),
    12: (-0.5258, -1.0707e-01, 3.9509e-02, -1.1843e-02, 2.3539e-03, -2.8372e-04, 1.8152e-05, -4.645e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11079570B2/embodiment-2")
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
