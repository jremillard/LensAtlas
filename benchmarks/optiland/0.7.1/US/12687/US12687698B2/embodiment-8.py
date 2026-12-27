"""US12687698B2/embodiment-8: miniature camera lens, 8 elements, 1.14 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1.14 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.3043, 0.6, (1.545, 56.1)),  # 1
    (3.0821, 2.616, None),
    (6.1016, 0.795, (1.544, 56)),
    (2.1932, 2.621, None),
    (-1.4933, 0.6, (1.544, 56)),  # 5
    (-1.7359, 0.0, None),
    (INF, 0.132, None),
    (3.5463, 1.35, (1.587, 28.3)),
    (-6.2671, 0.675, None),
    (INF, -0.031, None),  # 10: stop
    (6.3705, 0.3, (1.669, 19.5)),
    (1.5448, 0.02, (1.485, 53.2)),
    (1.2829, 1.117, (1.544, 56)),
    (-1.8858, -0.3, None),
    (INF, 0.419, None),  # 15
    (7.1907, 0.331, (1.66, 20.4)),
    (2.6697, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.108, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (0.761495, 5.8481422e-04, -5.1376685e-05, 1.3714113e-06, 3.9580506e-08, -3.4184807e-09, 9.7585691e-11, -1.5234867e-12, 1.3850423e-14, -6.9076356e-17, 1.4666095e-19, 0.0),
    2: (-1.2891, -7.0422589e-06, -1.2071011e-03, 7.5709846e-04, -1.9639627e-04, 2.9777198e-05, -2.8778732e-06, 1.7489792e-07, -6.0450127e-09, 9.0033141e-11, 0.0, 0.0),
    3: (-8.33332, -1.8411136e-02, 1.7091903e-02, -6.7914806e-03, 1.5702414e-03, -2.3411404e-04, 2.2774964e-05, -1.3937701e-06, 4.864913e-08, -7.3821358e-10, 0.0, 0.0),
    4: (-0.288601, -8.5956833e-03, 2.0863362e-02, -4.7057846e-03, -1.719661e-03, 8.8269897e-04, 1.5121671e-04, -1.7323417e-04, 3.9757425e-05, -3.0192864e-06, 0.0, 0.0),
    5: (-4.48997, -8.7219449e-02, 9.8532709e-02, -9.0383618e-02, 7.1770071e-02, -4.2604325e-02, 1.7906615e-02, -5.1245742e-03, 9.4300618e-04, -1.0013902e-04, 4.6490452e-06, 0.0),
    6: (-6.61166, -6.7071228e-02, 5.8129739e-02, -2.9523525e-02, 7.8788827e-03, 6.2951815e-03, -9.4734032e-03, 6.0383361e-03, -2.2728126e-03, 5.1536771e-04, -6.496702e-05, 3.4911471e-06),
    8: (0.0, 2.234888e-02, -5.9250845e-02, 8.4926588e-02, -8.4233437e-02, 5.8180646e-02, -2.6878427e-02, 7.8205956e-03, -1.2868417e-03, 9.0668827e-05, 0.0, 0.0),
    9: (0.0, -4.7698735e-03, 1.118954e-02, -1.3860674e-02, 1.8188875e-02, -1.7826566e-02, 1.0964492e-02, -3.9635163e-03, 7.5777176e-04, -5.8400099e-05, 0.0, 0.0),
    11: (23.3282, 1.4348387e-02, -1.8853364e-02, -2.0802831e-02, 2.1698466e-02, -1.4362303e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-17.0352, 6.9949858e-01, -2.8114831e+00, 1.1564795e+01, -3.5574871e+01, 7.2788436e+01, -9.4473637e+01, 7.4063381e+01, -3.1768707e+01, 5.6912522e+00, 0.0, 0.0),
    13: (-0.348697, 2.5645017e-01, -4.1226086e+00, 2.3886281e+01, -8.3555663e+01, 1.8047775e+02, -2.3944847e+02, 1.8915388e+02, -8.1282535e+01, 1.455722e+01, 0.0, 0.0),
    14: (-21.3152, -4.23286e-01, 1.077219e+00, -2.6690637e+00, 5.0733304e+00, -6.9516348e+00, 6.4897079e+00, -3.8773976e+00, 1.3308205e+00, -2.0021633e-01, 0.0, 0.0),
    16: (-68.7599, -2.0822686e-01, 1.9829108e-01, -3.5186442e-01, 3.456743e-01, -5.498447e-02, -3.2786134e-01, 4.0644893e-01, -2.0018679e-01, 3.498556e-02, 0.0, 0.0),
    17: (-6.54354, -1.6220431e-01, 1.3867539e-01, -1.8617276e-01, 2.2622771e-01, -2.0840038e-01, 1.3300807e-01, -5.3742115e-02, 1.2135226e-02, -1.1626154e-03, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687698B2/embodiment-8")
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
