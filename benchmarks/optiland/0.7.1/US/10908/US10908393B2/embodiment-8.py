"""US10908393B2/embodiment-8: wide-angle lens, 7 elements, 2.49 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.49 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.047, 0.25, (1.566, 37.4)),  # 1
    (2.236, 0.905, None),
    (5.5, 0.275, (1.66, 20.4)),
    (10.883, 0.875, None),
    (INF, -0.266, None),  # 5: stop
    (2.032, 0.684, (1.544, 56)),
    (-2.739, 0.337, None),
    (17.563, 0.2, (1.688, 18.7)),
    (2.491, 0.085, None),
    (2.168, 0.297, (1.544, 56)),  # 10
    (2.833, 0.687, None),
    (-30.59, 0.578, (1.544, 56)),
    (-0.785, 0.123, None),
    (8.684, 0.25, (1.574, 37.1)),
    (0.749, 0.6, None),  # 15
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.477, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-32.187, 1.2415e-01, -1.0249e-01, 5.2246e-02, -1.6084e-02, 1.7548e-03, 6.4109e-04, -2.8752e-04, 4.5236e-05, -2.6624e-06),
    2: (1.2195, 1.4893e-01, -1.1654e-01, 2.535e-01, -7.3213e-01, 1.2296e+00, -1.1874e+00, 6.6172e-01, -1.9848e-01, 2.47e-02),
    3: (1.239, -5.1575e-02, -1.6683e-01, 5.5417e-01, -1.218e+00, 1.6451e+00, -1.3721e+00, 6.8446e-01, -1.8535e-01, 2.0865e-02),
    4: (-80.468, -6.9567e-02, -1.4395e-01, 6.0153e-01, -1.5119e+00, 2.3745e+00, -2.3266e+00, 1.3838e+00, -4.5704e-01, 6.4638e-02),
    6: (-3.9812, 3.2102e-02, -3.107e-02, 4.6532e-02, -4.6294e-02, 1.4714e-02, 1.7977e-02, -6.8544e-03, -1.307e-02, 9.6697e-03),
    7: (-1.4055, 7.7091e-03, -5.9502e-02, 7.2972e-02, -6.4541e-02, 4.8411e-02, -3.8134e-03, 2.2218e-04, -3.0881e-02, 2.1708e-02),
    8: (-90.0, 1.1357e-01, -4.1155e-01, 4.6638e-01, -2.6185e-01, 3.5931e-02, 5.0792e-02, -3.5277e-03, -3.3116e-02, 1.4266e-02),
    9: (2.6419, 9.2493e-02, -4.7951e-01, 1.2195e+00, -2.6563e+00, 4.2081e+00, -4.4053e+00, 2.8591e+00, -1.0398e+00, 1.6121e-01),
    10: (-15.484, 2.3518e-03, -1.3776e-01, 5.6434e-01, -8.5387e-01, 5.2322e-01, 1.657e-01, -4.718e-01, 2.8117e-01, -5.9039e-02),
    11: (-11.961, -1.1766e-01, 1.0823e-01, -1.6733e-01, 4.0328e-01, -6.1365e-01, 5.7053e-01, -3.2174e-01, 1.0119e-01, -1.3693e-02),
    12: (-90.0, -5.3645e-02, 4.5953e-01, -1.0707e+00, 1.3946e+00, -1.1316e+00, 5.8994e-01, -1.9524e-01, 3.7793e-02, -3.2999e-03),
    13: (-6.234, -8.5137e-02, 5.8174e-01, -1.224e+00, 1.4014e+00, -9.457e-01, 3.8813e-01, -9.5609e-02, 1.3008e-02, -7.5089e-04),
    14: (12.876, 1.9012e-01, -5.1293e-01, 4.6558e-01, -2.351e-01, 7.0917e-02, -1.2316e-02, 1.0399e-03, -1.3414e-05, -2.4178e-06),
    15: (-5.6542, 2.1612e-02, -1.593e-01, 1.5989e-01, -8.9131e-02, 3.1158e-02, -6.9938e-03, 9.7875e-04, -7.7576e-05, 2.6512e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908393B2/embodiment-8")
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
