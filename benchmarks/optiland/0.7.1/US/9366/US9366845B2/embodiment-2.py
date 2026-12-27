"""US9366845B2/embodiment-2: miniature camera lens, 7 elements, 3.98 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.98 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.415, None),  # 1: stop
    (1.673, 0.732, (1.544, 55.9)),
    (18.815, 0.078, None),
    (2.979, 0.22, (1.65, 21.4)),
    (1.712, 0.316, None),  # 5
    (7.614, 0.406, (1.544, 55.9)),
    (-12.829, 0.131, None),
    (-13.333, 0.233, (1.65, 21.4)),
    (125.0, 0.141, None),
    (-3.55, 0.28, (1.639, 23.5)),  # 10
    (-6.89, 0.082, None),
    (2.189, 0.524, (1.544, 55.9)),
    (4.5, 0.331, None),
    (2.852, 0.539, (1.544, 55.9)),
    (1.466, 0.4, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.181, 1.2161e-03, -2.1059e-02, 4.9825e-02, -6.6592e-02, 4.4266e-02, -1.1917e-02, 0.0),
    3: (-25.097, -1.2617e-01, 3.5794e-01, -4.9464e-01, 3.8623e-01, -1.5896e-01, 2.5457e-02, 0.0),
    4: (-42.213, -1.5511e-01, 4.0395e-01, -5.1797e-01, 3.8718e-01, -1.5285e-01, 2.3777e-02, 0.0),
    5: (-17.319, 1.1895e-01, -2.3236e-01, 4.9764e-01, -5.6017e-01, 3.2592e-01, -6.5309e-02, 0.0),
    6: (-70.734, -3.1231e-02, -1.8346e-02, 2.9435e-02, -5.0615e-02, 2.7953e-02, -9.7137e-04, 0.0),
    7: (-69.565, -6.2345e-03, -2.59e-02, -1.2351e-02, -6.3732e-03, 2.7261e-04, 0.0, 0.0),
    8: (90.0, -2.7054e-02, -1.9293e-02, -1.1986e-02, 2.5025e-03, -5.4314e-04, 0.0, 0.0),
    9: (-90.0, -1.1638e-01, 1.2364e-01, -1.1263e-01, -1.19e-01, 3.0858e-01, -2.0355e-01, 4.5152e-02),
    10: (1.8511, -5.4728e-02, 2.3223e-01, -4.2344e-01, 4.0113e-01, -1.7134e-01, 2.433e-02, 0.0),
    11: (-5.179, -1.6881e-01, 2.6813e-01, -3.0123e-01, 2.1806e-01, -8.0785e-02, 1.1392e-02, 0.0),
    12: (-16.684, -3.9615e-02, 3.86e-02, -8.2939e-02, 5.0185e-02, -1.8395e-02, 3.1339e-03, 0.0),
    13: (-86.382, -2.1431e-03, 8.5664e-03, -2.6536e-02, 1.1174e-02, -1.7084e-03, 8.46e-05, 0.0),
    14: (-0.81998, -3.7628e-01, 1.9019e-01, -5.8449e-02, 1.3528e-02, -2.2724e-03, 2.3107e-04, -1.027e-05),
    15: (-1.5219, -2.8325e-01, 1.6639e-01, -7.5248e-02, 2.2744e-02, -4.179e-03, 4.1489e-04, -1.6956e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366845B2/embodiment-2")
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
