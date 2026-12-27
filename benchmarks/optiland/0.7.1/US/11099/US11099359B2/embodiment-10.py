"""US11099359B2/embodiment-10: miniature camera lens, 5 elements, 3.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3042, None),  # 1: stop
    (1.675, 0.7313, (1.546, 54.11)),
    (10.3223, 0.0748, None),
    (-259.6474, 0.2128, (1.666, 20.37)),
    (7.8636, 0.2946, None),  # 5
    (INF, 0.4645, (1.666, 20.37)),
    (INF, 0.3481, None),
    (-3.8105, 0.5845, (1.546, 54.11)),
    (-1.5277, 0.0549, None),
    (72.5897, 0.407, (1.666, 20.37)),  # 10
    (18.7775, 0.2254, None),
    (3.3845, 0.4503, (1.546, 54.11)),
    (1.2331, 0.5075, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4244, None),  # 15
    (INF, -0.004956, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.8288, 1.6407e-02, 3.5855e-02, -1.4225e-01, 3.4768e-01, -5.337e-01, 4.8796e-01, -2.5409e-01, 5.6131e-02, 0.0),
    3: (-0.6, -9.7698e-02, 7.7495e-02, 1.0394e-01, -6.2887e-01, 1.2692e+00, -1.4628e+00, 8.9633e-01, -2.2003e-01, 0.0),
    4: (-0.6, -1.2503e-01, 3.1669e-01, -3.8697e-01, 5.1489e-01, -6.4824e-01, 5.0646e-01, -1.5305e-01, 0.0, 0.0),
    5: (-12.0457, -7.4221e-02, 2.4764e-01, -2.3407e-01, 3.3461e-02, 3.9285e-01, -6.9133e-01, 5.4605e-01, -1.5697e-01, 0.0),
    6: (21.8525, -1.6251e-01, 1.4818e-01, -7.1481e-01, 1.7663e+00, -2.5369e+00, 1.902e+00, -5.7139e-01, 0.0, 0.0),
    7: (-14.7928, -1.0478e-01, 8.5806e-02, -2.4789e-01, 3.5302e-01, -2.5333e-01, 7.2099e-02, 1.1103e-02, -7.6366e-03, 0.0),
    8: (1.5922, -6.3175e-02, 1.316e-01, -5.1386e-03, -5.1557e-01, 9.2588e-01, -7.33e-01, 2.8492e-01, -4.4675e-02, 0.0),
    9: (-0.895, 3.0078e-02, -3.8959e-02, 3.3254e-02, -7.9953e-02, 9.8971e-02, -5.1989e-02, 1.2604e-02, -1.1919e-03, 0.0),
    10: (-6.0, 2.0364e-01, -3.6848e-01, 2.542e-01, -1.2809e-01, 5.8101e-02, -2.3806e-02, 6.2015e-03, -6.0907e-04, -1.4975e-05),
    11: (-6.0, 3.0668e-01, -5.1497e-01, 4.1416e-01, -2.1612e-01, 7.5867e-02, -1.7633e-02, 2.5848e-03, -2.1474e-04, 7.6389e-06),
    12: (-1.1826, -1.4756e-01, -5.7416e-02, 8.8251e-02, -3.7903e-02, 8.3787e-03, -1.0141e-03, 5.9943e-05, -7.7309e-07, -5.0299e-08),
    13: (-4.9961, -1.3968e-01, 5.6752e-02, -1.8169e-02, 5.3171e-03, -1.3214e-03, 2.4049e-04, -2.8745e-05, 1.9858e-06, -5.9353e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-10")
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
