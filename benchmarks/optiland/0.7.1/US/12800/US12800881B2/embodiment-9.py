"""US12800881B2/embodiment-9: miniature camera lens, 6 elements, 2.64 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.64 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.5966, 1.598, (1.544, 56)),  # 1
    (21.1422, 1.961, None),
    (INF, 0.361, None),  # 3: stop
    (11.3268, 1.354, (1.562, 44.6)),
    (-2.6819, 0.072, None),  # 5
    (-3.6798, 0.362, (1.697, 16.3)),
    (-35.5569, 0.127, None),
    (18.0024, 1.338, (1.551, 44.8)),
    (4.1842, 0.05, None),
    (2.522, 1.862, (1.544, 56)),  # 10
    (-4.1908, -0.664, None),
    (INF, 0.714, None),
    (2.3048, 0.731, (1.686, 18.4)),
    (2.0848, 0.881, None),
    (INF, 0.4, (1.517, 64.2)),  # 15
    (INF, 1.213, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.505023, 2.24e-02, -3e-03, 3.58731e-04, -2.99415e-05, 1.63868e-06, -5.20362e-08, 7.31332e-10, 0.0, 0.0),
    2: (-85.6042, 2.5136e-02, 1.38336e-03, -2.07918e-03, 7.45687e-04, -1.16985e-04, 7.43075e-06, 0.0, 0.0, 0.0),
    4: (-88.7976, -7.85757e-03, 2.74976e-03, -4.6764e-03, 5.95332e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-2.677, -4.74079e-02, 2.93494e-02, -1.34931e-02, 2.63384e-03, -2.03847e-04, 0.0, 0.0, 0.0, 0.0),
    6: (-19.1394, -6.92128e-02, 4.19098e-02, -1.99551e-02, 5.36563e-03, -5.33905e-04, 0.0, 0.0, 0.0, 0.0),
    7: (-4.77608, -8.4563e-03, 5.69009e-04, 4.61954e-04, 2.63597e-05, -1.19315e-05, 0.0, 0.0, 0.0, 0.0),
    8: (38.9896, -2.04103e-02, 7.43698e-03, -7.18906e-04, 7.2302e-06, 1.44138e-06, 0.0, 0.0, 0.0, 0.0),
    9: (0.962855, -6.63397e-02, -8.22708e-03, 1.2075e-02, -4.68012e-03, 9.68736e-04, -1.10023e-04, 6.31794e-06, -1.39502e-07, 0.0),
    10: (-1.27853, -3.18716e-02, -2.10825e-03, 4.5074e-03, -1.58454e-03, 2.58354e-04, -2.13708e-05, 7.97907e-07, -6.47469e-09, 0.0),
    11: (0.368175, 6.46192e-02, -4.38944e-02, 2.02124e-02, -5.79161e-03, 1.00055e-03, -1.02345e-04, 5.72523e-06, -1.34435e-07, 0.0),
    13: (-2.16599, 6.50495e-02, -4.29816e-02, 9.22594e-03, -3.61148e-04, -4.48609e-04, 1.44516e-04, -2.08213e-05, 1.50648e-06, -4.46235e-08),
    14: (-1.79392, 8.31113e-02, -5.59139e-02, 1.59243e-02, -2.80739e-03, 3.33987e-04, -2.75141e-05, 1.53432e-06, -5.24208e-08, 8.20694e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800881B2/embodiment-9")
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
