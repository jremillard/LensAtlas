"""US9405100B2/embodiment-8: miniature camera lens, 6 elements, 3.75 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (1.634, 0.422, (1.544, 55.9)),
    (7.993, 0.133, None),
    (2.74, 0.24, (1.64, 23.3)),
    (1.646, 0.23, None),  # 5
    (14.616, 0.25, (1.544, 55.9)),
    (-86.443, 0.156, None),
    (100.0, 0.312, (1.544, 55.9)),
    (-3.424, 0.391, None),
    (-0.788, 0.28, (1.64, 23.3)),  # 10
    (-1.036, 0.123, None),
    (2.018, 1.116, (1.544, 55.9)),
    (1.636, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.226, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.027168, 4.4163e-03, 2.3039e-02, -1.7095e-02, -2.9339e-02, 9.9529e-02, -7.7512e-02, 0.0),
    3: (-68.822, -8.0677e-02, 1.4665e-01, -1.1445e-01, -7.0578e-03, 4.2875e-02, -3.6527e-02, 0.0),
    4: (-32.439, -1.2812e-01, 8.7887e-02, 1.9406e-02, -1.3469e-01, 4.4865e-02, 1.5158e-02, 0.0),
    5: (-8.802, -1.9572e-02, 9.9597e-03, 1.1952e-01, -2.509e-01, 1.5331e-01, -2.4257e-02, 0.0),
    6: (-89.828, -2.3676e-02, -2.1991e-02, 2.7782e-02, 1.7926e-03, -5.6449e-05, 0.0, 0.0),
    7: (1.0, -4.1131e-02, -2.0921e-02, -2.2773e-03, 4.3882e-02, -1.1873e-05, 0.0, 0.0),
    8: (-3.2429, -1.0146e-01, -3.9893e-02, 2.2123e-02, -1.8964e-02, 2.0746e-02, 6.1208e-02, -4.847e-02),
    9: (3.3303, -4.5648e-02, -4.2874e-02, 1.9586e-02, 3.3795e-02, -2.3182e-03, 1.1093e-03, 0.0),
    10: (-3.3077, -8.1619e-02, -2.0633e-02, 1.2212e-01, -4.4025e-02, -7.9093e-03, 2.5948e-03, 4.5007e-04),
    11: (-0.80426, 1.1978e-01, -2.6545e-02, 2.4245e-02, 8.1061e-03, -3.4715e-03, -2.7535e-03, 7.1272e-04),
    12: (-19.814, -1.2012e-01, 6.74e-02, -4.1778e-02, 2.1037e-02, -5.8863e-03, 8.2483e-04, -4.5893e-05),
    13: (-7.3813, -5.1343e-02, 1.9885e-02, -7.864e-03, 2.1725e-03, -3.8311e-04, 3.8278e-05, -1.6059e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9405100B2/embodiment-8")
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
