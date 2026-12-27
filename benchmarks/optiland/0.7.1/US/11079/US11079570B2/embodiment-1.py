"""US11079570B2/embodiment-1: miniature camera lens, 5 elements, 4.21 mm, f/1.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10000.0
STOP = 4
EPD = 4.21 / 1.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.458, None),  # 1
    (2.348, 0.778, (1.573, 61.2)),
    (7.643, 0.156, None),
    (INF, 0.236, None),  # 4: stop
    (-4.171, 0.326, (1.498, 56.8)),  # 5
    (-4.937, 0.03, None),
    (1.881, 0.282, (1.627, 19.4)),
    (1.638, 0.518, None),
    (-69.169, 1.328, (1.627, 19.4)),
    (-2.412, 0.957, None),  # 10
    (5.778, 0.4, (1.627, 19.4)),
    (1.59, 0.3, None),
    (INF, 0.21, (1.501, 64.2)),
    (INF, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-21.208, 1.8811e-01, -2.3198e-01, 2.5167e-01, -1.8543e-01, 8.5644e-02, -2.2027e-02, 2.4205e-03, 0.0, 0.0),
    3: (-50.0, -1.3744e-03, 4.3886e-02, -1.607e-01, 3.0688e-01, -3.4183e-01, 2.3206e-01, -9.4201e-02, 2.0954e-02, -1.9513e-03),
    5: (-6.042, 7.5483e-02, -1.1411e-01, 1.0282e-01, -5.4313e-02, 1.3816e-02, -1.2168e-03, 0.0, 0.0, 0.0),
    6: (-9.0669, 9.3875e-03, 7.1419e-03, -2.8638e-02, 2.6753e-02, -1.3935e-02, 2.9707e-03, 0.0, 0.0, 0.0),
    7: (-1.0427, -1.9197e-01, 8.3652e-02, -5.2045e-02, 1.3533e-02, -7.2165e-04, 0.0, 0.0, 0.0, 0.0),
    8: (-2.5767, -1.1477e-01, 3.7198e-02, -1.7149e-02, 1.0403e-03, 3.0887e-04, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, -1.0849e-02, 3.4905e-03, -1.3873e-02, 1.3342e-02, -7.9538e-03, 1.4853e-03, 0.0, 0.0, 0.0),
    10: (-12.453, -1.0401e-01, 6.9914e-02, -4.0792e-02, 1.6226e-02, -3.8528e-03, 4.0694e-04, 0.0, 0.0, 0.0),
    11: (-33.209, -2.0339e-01, 7.8335e-02, -1.2033e-02, -2.2658e-03, 1.0098e-03, -8.9626e-05, 0.0, 0.0, 0.0),
    12: (-6.7918, -9.4641e-02, 3.6485e-02, -8.6572e-03, 9.9082e-04, -5.0286e-05, 1.332e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11079570B2/embodiment-1")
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
