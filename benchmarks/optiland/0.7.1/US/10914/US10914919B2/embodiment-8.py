"""US10914919B2/embodiment-8: miniature camera lens, 7 elements, 6.86 mm, f/1.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.86 / 1.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.307, 1.699, (1.545, 56.1)),  # 1
    (-29.74, 0.113, None),
    (INF, 0.1, None),  # 3: stop
    (4.324, 0.183, (1.669, 19.5)),
    (2.045, 0.396, None),  # 5
    (6.819, 0.42, (1.639, 23.5)),
    (7.914, 0.117, None),
    (INF, 0.452, None),
    (38.854, 0.18, (1.639, 23.5)),
    (12.723, 0.113, None),  # 10
    (14.862, 0.346, (1.688, 18.7)),
    (-101.516, 0.987, None),
    (2.041, 0.293, (1.544, 55.9)),
    (1.56, 0.641, None),
    (-3.393, 0.51, (1.688, 18.7)),  # 15
    (-14.468, 0.15, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.128, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.24349, 1.8381e-04, 1.5589e-03, -6.2796e-04, 1.6691e-04, -1.4584e-05, 0.0, 0.0),
    2: (-71.074, 5.0699e-03, 7.2983e-03, -5.3385e-03, 1.6028e-03, -2.3253e-04, 1.3419e-05, 0.0),
    4: (-83.221, -7.2283e-02, 9.4348e-02, -6.2117e-02, 2.2832e-02, -4.3188e-03, 3.2848e-04, 0.0),
    5: (-10.974, -5.0437e-02, 9.4688e-02, -5.2925e-02, 1.4449e-02, -7.853e-04, 6.4354e-08, 0.0),
    6: (1.0323, -2.1641e-02, 2.7527e-02, -5.0228e-03, -3.2999e-03, 2.1355e-03, -2.6728e-04, 0.0),
    7: (7.6871, -9.7771e-03, 7.0858e-03, 2.4163e-03, -6.479e-03, 2.3734e-03, -3.0344e-04, 1.6125e-08),
    9: (-3.8499, -2.6212e-02, -5.0726e-02, 3.0189e-02, -3.3332e-02, 3.0469e-02, -1.3608e-02, 2.1884e-03),
    10: (-82.589, -3.212e-02, 2.5092e-02, -5.8777e-02, 5.9311e-02, -2.8469e-02, 6.7903e-03, -6.4499e-04),
    11: (45.136, -7.547e-02, 8.0588e-02, -3.2961e-02, 7.2988e-03, -8.1343e-04, 2.8196e-05, 0.0),
    12: (-52.935, -7.048e-02, 5.55e-02, -1.9525e-02, 5.0593e-03, -7.8712e-04, 4.6972e-05, 0.0),
    13: (-6.0377, -1.0313e-01, -2.2255e-02, 2.164e-02, -3.2397e-03, -5.3545e-04, 1.8216e-04, -1.2919e-05),
    14: (-2.0587, -1.3053e-01, 1.7678e-02, 1.2143e-02, -7.0117e-03, 1.598e-03, -1.7804e-04, 7.9138e-06),
    15: (-39.112, -1.63e-01, 1.3614e-01, -5.0711e-02, 1.0352e-02, -1.243e-03, 8.3892e-05, -2.455e-06),
    16: (-34.406, -2.581e-01, 1.7304e-01, -5.5964e-02, 1.0378e-02, -1.1605e-03, 7.4008e-05, -2.0657e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914919B2/embodiment-8")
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
