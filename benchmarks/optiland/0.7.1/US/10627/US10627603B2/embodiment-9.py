"""US10627603B2/embodiment-9: miniature camera lens, 6 elements, 8.36 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.36 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.086, None),  # 1: stop
    (2.699, 1.46, (1.534, 55.9)),
    (38.608, 0.26, None),
    (22.257, 0.429, (1.511, 56.8)),
    (-21.316, 0.212, None),  # 5
    (6.454, 0.343, (1.688, 18.7)),
    (2.211, 1.852, None),
    (-16.96, 0.686, (1.688, 18.7)),
    (-5.657, 0.12, None),
    (3.429, 0.446, (1.511, 56.8)),  # 10
    (2.561, 0.638, None),
    (5.81, 0.33, (1.529, 45.4)),
    (3.727, 0.5, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.923, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.07651, -6.5698e-04, 1.0591e-04, -1.3353e-05, -7.276e-06, 1.7004e-06, 0.0, 0.0),
    3: (88.818, -7.3636e-03, 4.9334e-03, -1.5593e-03, 2.9248e-04, -2.2073e-05, 0.0, 0.0),
    4: (-90.0, -8.3424e-03, 1.4802e-02, -8.1147e-03, 2.5416e-03, -3.5279e-04, 1.6517e-05, 0.0),
    5: (-60.613, 2.3418e-02, -8.1476e-03, 1.9821e-03, -7.4654e-04, 4.6465e-04, -8.0761e-05, 0.0),
    6: (-59.414, 5.6905e-03, -2.1405e-02, 1.1661e-02, -3.167e-03, 5.8266e-04, -7.0825e-05, 0.0),
    7: (-1.2343, -2.8261e-02, 7.8623e-03, 4.3634e-04, 4.0962e-04, -1.1373e-04, 0.0, 0.0),
    8: (58.91, 1.0529e-02, -1.8625e-04, -4.3677e-04, 7.9249e-05, 8.52e-06, 0.0, 0.0),
    9: (-36.538, -4.473e-02, 3.4431e-02, -1.6203e-02, 4.5862e-03, -7.9192e-04, 7.4619e-05, -2.3689e-06),
    10: (-9.5947, -6.9377e-02, 2.8731e-02, -1.0676e-02, 2.1422e-03, -2.6039e-04, 1.3421e-05, 8.0017e-07),
    11: (-3.3695, -4.9303e-02, 1.3239e-02, -1.9996e-03, -2.6116e-04, 1.3359e-04, -1.7996e-05, 7.7769e-07),
    12: (0.67415, -9.0432e-02, 2.9831e-02, -6.9315e-03, 9.3257e-04, -7.3247e-05, 2.8501e-06, -1.0295e-07),
    13: (-18.685, -6.1088e-02, 1.6338e-02, -3.5102e-03, 4.1947e-04, -2.9611e-05, 2.0279e-06, -9.3193e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627603B2/embodiment-9")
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
