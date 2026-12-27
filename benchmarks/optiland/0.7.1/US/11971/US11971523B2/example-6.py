"""US11971523B2/example-6: miniature camera lens, 8 elements, 4.33 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.33 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3325, None),  # 1: stop
    (2.2027, 0.4722, (1.54, 55.9)),
    (6.6552, 0.2727, None),
    (11.5032, 0.2, (1.7, 30.3)),
    (2.4375, 0.0656, None),  # 5
    (3.1261, 0.6647, (1.62, 60.3)),
    (-2.8397, 0.1, None),
    (60.66, 0.2, (1.61, 61.2)),
    (5.8852, 0.3474, None),
    (-55.4332, 0.188, (1.7, 30.3)),  # 10
    (-31.0456, 0.15, None),
    (8.5787, 0.4268, (1.75, 44.9)),
    (9.4856, 0.6176, None),
    (11.1912, 0.4731, (1.54, 55.9)),
    (13.9303, 0.155, None),  # 15
    (-3.9616, 0.7562, (1.72, 29.6)),
    (5.6906, 0.1506, None),
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0353, -2.85e-03, 6.812e-03, -3.369e-02, 7.2793e-02, -9.846e-02, 8.507e-02, -4.6e-02, 1.4539e-02, -2.09e-03),
    3: (5.2805, 2.475e-03, -4.463e-02, 1.521e-01, -3.9237e-01, 6.1829e-01, -5.9569e-01, 3.4125e-01, -1.0552e-01, 1.3165e-02),
    4: (74.65, -1.2318e-01, 3.9155e-02, -5.022e-02, 3.0196e-02, 3.8173e-02, -8.116e-02, 5.6034e-02, -1.657e-02, 1.373e-03),
    5: (-0.0778, -1.1555e-01, 6.0392e-02, -4.252e-02, -1.059e-01, 2.981e-01, -3.3168e-01, 1.9835e-01, -6.288e-02, 8.305e-03),
    6: (0.7388, -1.606e-02, 2.1868e-02, -2.417e-02, -5.589e-02, 1.2642e-01, -1.1032e-01, 5.0167e-02, -1.09e-02, 7.05e-04),
    7: (-0.1174, 2.6144e-02, -3.142e-02, 3.6462e-02, -3.283e-02, 4.824e-03, 2.6827e-02, -2.91e-02, 1.3249e-02, -2.37e-03),
    8: (-80.0, 3.9502e-02, -6.12e-03, -1.283e-02, -4.15e-03, -9.88e-03, 4.7089e-02, -4.151e-02, 1.5052e-02, -2.05e-03),
    9: (-15.5766, -2.164e-02, 4.8698e-02, -7.28e-02, 1.0453e-01, -1.8486e-01, 2.1656e-01, -1.4355e-01, 5.0778e-02, -7.6e-03),
    10: (80.0, -5.345e-02, -9.506e-02, 2.0442e-01, -2.2421e-01, 1.6171e-01, -9.687e-02, 4.1304e-02, -7.83e-03, -1.1e-05),
    11: (80.0, 3.0843e-02, -2.4424e-01, 4.1461e-01, -4.4263e-01, 3.4682e-01, -2.119e-01, 9.4387e-02, -2.53e-02, 2.966e-03),
    12: (19.6087, 4.4768e-02, -1.5528e-01, 1.5682e-01, -7.988e-02, -2.229e-02, 6.3071e-02, -4.234e-02, 1.337e-02, -1.69e-03),
    13: (32.6871, -1.28e-02, -3.984e-02, 2.7535e-02, -9.96e-03, -6.66e-03, 9.95e-03, -5.35e-03, 1.401e-03, -1.5e-04),
    14: (35.6909, -9.449e-02, -4.024e-02, -3.566e-02, 9.8247e-02, -9.989e-02, 5.967e-02, -2.125e-02, 4.011e-03, -2.9e-04),
    15: (10.8651, -5.91e-03, -6.661e-02, 4.3371e-02, -4.6e-03, -9.32e-03, 5.936e-03, -1.66e-03, 2.29e-04, -1.2e-05),
    16: (-0.3669, 6.205e-03, 7.577e-03, 9.645e-03, -1.577e-02, 8.627e-03, -2.63e-03, 4.89e-04, -5.5e-05, 2.92e-06),
    17: (-7.1738, -4.607e-02, 2.6363e-02, -1.054e-02, 2.689e-03, -4.5e-04, 4.9e-05, -3.4e-06, 1.44e-07, -2.7e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11971523B2/example-6")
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
