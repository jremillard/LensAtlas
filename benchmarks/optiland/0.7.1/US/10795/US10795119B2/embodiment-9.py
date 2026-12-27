"""US10795119B2/embodiment-9: wide-angle lens, 6 elements, 2.45 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.45 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.059, 0.2, (1.545, 56)),  # 1
    (1.69, 1.048, None),
    (2.079, 0.604, (1.507, 70.5)),
    (-4.561, -0.1, None),
    (INF, 0.484, None),  # 5: stop
    (2.205, 0.2, (1.669, 19.5)),
    (1.865, 0.175, None),
    (9.452, 0.749, (1.544, 55.9)),
    (-9.157, 0.314, None),
    (8.985, 0.742, (1.544, 55.9)),  # 10
    (-1.204, 0.134, None),
    (-98.696, 0.51, (1.669, 19.5)),
    (1.258, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.381, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-7.0071, 1.1532e-01, -1.0601e-01, 4.9751e-02, -1.4903e-02, 2.5551e-03, -1.9013e-04, 0.0, 0.0, 0.0),
    2: (-8.0708, 3.5644e-01, -2.2822e-01, 1.1028e-01, -2.6442e-02, -9.7756e-04, 1.1487e-03, 0.0, 0.0, 0.0),
    3: (2.0188, -1.7416e-02, -1.4752e-02, 1.4575e-02, -5.4595e-02, 5.3022e-02, -2.448e-02, 0.0, 0.0, 0.0),
    4: (17.325, -2.7088e-02, 7.7022e-02, -1.1513e-01, 2.0395e-01, -1.9252e-01, 8.1599e-02, 0.0, 0.0, 0.0),
    6: (-9.6336, -1.1847e-01, 2.0141e-02, -1.5226e-01, 1.9237e-01, -1.1294e-01, 2.7363e-02, 0.0, 0.0, 0.0),
    7: (-0.31097, -2.0999e-01, 1.2145e-01, -1.728e-01, 1.5617e-01, -7.0731e-02, 1.6336e-02, 0.0, 0.0, 0.0),
    8: (-71.115, -3.7468e-02, 4.1425e-02, 1.7156e-02, -8.424e-02, 7.4653e-02, -2.6125e-02, 3.0944e-03, 0.0, 0.0),
    9: (-73.366, -6.6108e-02, -1.078e-01, 1.2376e-01, -6.1539e-02, 1.409e-02, -1.3644e-04, -2.8551e-04, 0.0, 0.0),
    10: (8.1327, 9.1689e-02, -4.8674e-02, -2.0078e-01, 3.3475e-01, -3.0364e-01, 1.754e-01, -6.4427e-02, 1.352e-02, -1.2016e-03),
    11: (-0.66538, 7.9182e-01, -1.0906e+00, 1.2271e+00, -1.0972e+00, 6.8224e-01, -2.7774e-01, 7.0065e-02, -9.8768e-03, 5.9373e-04),
    12: (-12.922, 3.649e-01, -9.2201e-01, 1.0719e+00, -8.1486e-01, 3.8833e-01, -1.1333e-01, 1.963e-02, -1.8456e-03, 7.2161e-05),
    13: (-1.4269, -2.2585e-01, 1.1104e-01, -4.8484e-02, 1.6755e-02, -4.3553e-03, 8.0514e-04, -9.7923e-05, 6.9311e-06, -2.1476e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795119B2/embodiment-9")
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
