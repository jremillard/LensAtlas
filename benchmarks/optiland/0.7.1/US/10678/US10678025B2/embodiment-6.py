"""US10678025B2/embodiment-6: wide-angle lens, 7 elements, 3.39 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 3.39 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (-31.98, 0.434, (1.545, 56.1)),
    (-3.56, 0.03, None),
    (1.915, 0.26, (1.669, 19.3)),
    (1.434, 0.187, None),  # 5
    (INF, 0.151, None),  # 6: stop
    (42.171, 0.676, (1.544, 56)),
    (-1.758, 0.03, None),
    (INF, 0.0, None),
    (4.281, 0.27, (1.638, 22.1)),  # 10
    (2.418, 0.654, None),
    (-1.881, 0.639, (1.545, 54.8)),
    (-0.79, 0.03, None),
    (-3.994, 0.3, (1.571, 34.8)),
    (3.907, 0.045, None),  # 15
    (1.574, 0.433, (1.544, 56)),
    (0.924, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-82.238, 4.5145e-02, -2.7921e-02, 1.2372e-02, -3.5266e-03, 2.6337e-04, 0.0, 0.0),
    3: (-56.605, 2.5142e-02, -2.7885e-02, 1.8121e-02, -7.3154e-03, 1.2516e-03, 5.1584e-05, 0.0),
    4: (-6.3405, -1.9672e-02, -6.4505e-02, -4.5543e-03, 4.8922e-02, -1.873e-02, 0.0, 0.0),
    5: (-6.2823, -3.8936e-02, 2.0151e-02, -1.3232e-01, 1.2751e-01, 0.0, 0.0, 0.0),
    7: (-43.389, -3.9856e-02, -3.3505e-02, -8.2229e-02, 3.4005e-02, 0.0, 0.0, 0.0),
    8: (-1.1668, -6.7013e-02, 7.1709e-02, -2.244e-01, 2.0752e-01, -8.2979e-02, 0.0, 0.0),
    10: (-2.6511, -1.5076e-01, 2.1442e-01, -3.3359e-01, 3.1774e-01, -1.4461e-01, 2.4895e-02, 0.0),
    11: (-9.2234, -7.3757e-02, 1.0751e-01, -1.3202e-01, 9.3848e-02, -3.0981e-02, 3.5273e-03, 0.0),
    12: (-3.81, -1.5511e-01, 3.2693e-01, -5.2864e-01, 5.9945e-01, -3.8512e-01, 1.2908e-01, -1.7855e-02),
    13: (-3.6821, -1.7147e-01, 2.323e-01, -3.0494e-01, 2.4931e-01, -9.9937e-02, 1.8683e-02, -1.2962e-03),
    14: (3.1996, 3.4699e-01, -4.0166e-01, 2.5376e-01, -1.049e-01, 2.846e-02, -4.8457e-03, 3.9675e-04),
    15: (-97.066, 1.3983e-01, -1.6718e-01, 8.2358e-02, -2.3995e-02, 4.1437e-03, -3.9084e-04, 1.5562e-05),
    16: (-5.4552, -1.4166e-01, 4.3114e-02, -6.828e-03, 7.8915e-04, -8.6856e-05, 7.1953e-06, -2.6368e-07),
    17: (-4.7081, -9.6295e-02, 3.3851e-02, -7.0286e-03, 8.1785e-04, -4.6136e-05, 5.5161e-07, 3.1544e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10678025B2/embodiment-6")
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
