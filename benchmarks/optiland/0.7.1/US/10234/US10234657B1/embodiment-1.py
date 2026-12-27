"""US10234657B1/embodiment-1: miniature camera lens, 7 elements, 3.615 mm, f/1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.615 / 1.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (1.945, 0.341, (1.73, 48.9)),
    (3.504, 0.028, None),
    (2.048, 0.295, (1.64, 22.4)),
    (1.534, 0.259, None),  # 5
    (6.216, 0.6, (1.544, 55.95)),
    (-3.496, 0.041, None),
    (-4.759, 0.23, (1.64, 22.4)),
    (-29.839, 0.339, None),
    (7.531, 0.293, (1.64, 22.4)),  # 10
    (7.768, 0.408, None),
    (3.355, 0.524, (1.544, 55.95)),
    (-4.978, 0.305, None),
    (4.180494, 0.255, (1.535, 56.1)),
    (1.041817, 0.298, None),  # 15
    (INF, 0.21, (1.516, 64.16)),
    (INF, 0.273, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.5367, 4.4087e-03, -2.0142e-03, 5.9067e-02, -1.2362e-01, 1.7231e-01, -1.1659e-01, 3.4596e-02),
    3: (9.4592, -3.0202e-01, 1.1171e+00, -2.6474e+00, 4.2681e+00, -4.3474e+00, 2.5303e+00, -6.4585e-01),
    4: (-0.57648, -4.2984e-01, 1.3622e+00, -2.9988e+00, 4.6065e+00, -4.5421e+00, 2.5649e+00, -6.3784e-01),
    5: (0.049201, -1.3738e-01, 1.5344e-01, 1.1855e-02, -4.576e-01, 8.7035e-01, -7.3231e-01, 2.4298e-01),
    6: (34.792, -3.8812e-02, -2.9258e-04, 3.6745e-02, -1.4829e-01, 2.0633e-01, -1.4936e-01, 4.0342e-02),
    7: (9.2545, -2.9158e-01, 5.356e-01, -8.2416e-01, 8.5031e-01, -5.5242e-01, 2.1015e-01, -4.185e-02),
    8: (17.757, -3.9559e-01, 5.7403e-01, -8.5846e-01, 7.9796e-01, -4.0451e-01, 9.1119e-02, -1.0144e-02),
    9: (-68.13, -1.7968e-01, 1.653e-01, -2.884e-01, 2.5602e-01, -1.1706e-01, 2.2821e-02, -8.6104e-04),
    10: (-49.915, -1.21e-01, 1.2061e-01, -8.0546e-02, -2.5725e-02, 2.8488e-02, 2.6837e-03, -3.5813e-03),
    11: (-90.0, -1.4751e-01, 4.2436e-02, 1.3089e-01, -2.1955e-01, 1.4123e-01, -4.0616e-02, 4.3462e-03),
    12: (-2.8774, 6.5375e-02, -2.246e-01, 1.7306e-01, -7.3191e-02, 1.5059e-02, -1.2384e-03, -6.5219e-06),
    13: (-64.102, 2.8705e-01, -4.1725e-01, 2.7893e-01, -1.0756e-01, 2.3988e-02, -2.8453e-03, 1.3545e-04),
    14: (-10.917, -2.4684e-01, 1.8596e-02, 4.9295e-02, -2.1841e-02, 4.0785e-03, -3.6283e-04, 1.2531e-05),
    15: (-4.6654, -1.829e-01, 8.6376e-02, -2.3664e-02, 3.5607e-03, -2.8295e-04, 1.1082e-05, -1.6885e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10234657B1/embodiment-1")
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
