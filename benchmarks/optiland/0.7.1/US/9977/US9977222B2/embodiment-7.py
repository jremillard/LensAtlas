"""US9977222B2/embodiment-7: miniature camera lens, 6 elements, 3.94 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.94 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3, None),  # 1: stop
    (1.376, 0.494, (1.544, 55.9)),
    (6.39, 0.111, None),
    (12.787, 0.23, (1.639, 23.3)),
    (2.826, 0.177, None),  # 5
    (INF, 0.036, None),
    (4.105, 0.329, (1.544, 55.9)),
    (-96.171, 0.277, None),
    (-1.688, 0.302, (1.639, 23.3)),
    (-1.986, 0.246, None),  # 10
    (2.825, 0.367, (1.544, 55.9)),
    (2.593, 0.285, None),
    (2.628, 0.591, (1.535, 55.8)),
    (1.629, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.336, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2505, 9.3955e-03, -5.2465e-03, 1.4106e-01, -4.9306e-01, 7.1251e-01, -4.2279e-01, 0.0),
    3: (-15.592, -1.292e-01, 2.4227e-01, -4.0069e-01, 6.4843e-01, -8.0996e-01, 3.3622e-01, 0.0),
    4: (-77.637, -2.9498e-01, 8.1006e-01, -1.186e+00, 1.4534e+00, -1.3739e+00, 6.0887e-01, 0.0),
    5: (-54.142, 2.0715e-02, 3.6564e-02, 5.7966e-01, -1.2419e+00, 1.2088e+00, -3.3569e-01, 0.0),
    7: (2.551, -1.7051e-01, -1.9471e-01, 8.2041e-01, -1.9515e+00, 2.2486e+00, -8.0409e-01, 0.0),
    8: (33.789, -4.4707e-02, -7.5462e-02, -9.9864e-02, 1.5529e-01, -3.9315e-02, 1.0134e-01, -3.8986e-02),
    9: (-2.2449, 6.4775e-02, -9.3866e-02, 1.7564e-01, -3.786e-01, 5.0336e-01, -2.3621e-01, 0.0),
    10: (-3.5517, 3.7056e-03, -1.1357e-01, 2.9245e-01, -3.9079e-01, 3.9861e-01, -2.249e-01, 4.8042e-02),
    11: (-1.8943, -4.2169e-02, -9.3687e-02, -3.5761e-03, 9.3846e-02, -8.981e-02, 3.3752e-02, -4.4192e-03),
    12: (-26.644, 8.435e-02, -2.1017e-01, 1.5635e-01, -6.9465e-02, 1.6722e-02, -1.7573e-03, 3.8924e-05),
    13: (-0.00031014, -3.3224e-01, 1.1941e-01, -2.1979e-02, 3.7283e-03, -8.1727e-04, 1.1714e-04, -6.571e-06),
    14: (-1.0064, -2.8496e-01, 1.4101e-01, -5.8553e-02, 1.7485e-02, -3.2544e-03, 3.2772e-04, -1.3439e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977222B2/embodiment-7")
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
