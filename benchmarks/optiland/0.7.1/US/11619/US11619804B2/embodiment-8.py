"""US11619804B2/embodiment-8: wide-angle lens, 6 elements, 2.69 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.69 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (200.0, 0.424, (1.545, 56)),  # 1
    (-25.114, 0.03, None),
    (1.597, 0.25, (1.639, 23.5)),
    (1.707, 0.126, None),
    (INF, 0.096, None),  # 5: stop
    (9.884, 0.555, (1.544, 55.9)),
    (-2.275, -0.304, None),
    (INF, 0.475, None),
    (-2.86, 0.27, (1.66, 20.4)),
    (-28.374, 0.305, None),  # 10
    (-2.553, 0.675, (1.544, 55.9)),
    (-0.702, 0.03, None),
    (1.945, 0.484, (1.544, 55.9)),
    (0.636, 0.874, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 1.0451e-01, -5.1979e-02, 2.9485e-02, -7.8213e-03, 7.1094e-05, 1.666e-04, 0.0),
    2: (85.019, 1.1891e-01, -7.7672e-02, 3.2675e-02, -2.3387e-02, 1.3928e-02, -3.0511e-03, 0.0),
    3: (-2.8204, -1.0826e-01, -5.5452e-02, 1.2091e-01, -8.6935e-01, 1.455e+00, -6.7667e-01, 0.0),
    4: (-9.8468, -1.6082e-02, 1.1325e-01, -1.8525e+00, 6.624e+00, -1.1529e+01, 9.1114e+00, 0.0),
    6: (53.933, -5.0105e-02, 2.406e-01, -2.4516e+00, 1.0346e+01, -2.2846e+01, 2.3927e+01, -8.857e+00),
    7: (2.3662, -2.2565e-01, -4.8752e-01, 4.0769e+00, -1.5658e+01, 3.1554e+01, -3.3024e+01, 1.3936e+01),
    9: (8.7996, -6.4638e-01, 6.2025e-01, -1.1422e+00, 2.8611e+00, -4.3173e+00, 2.6876e+00, 1.4869e-01),
    10: (90.0, -4.1353e-01, 3.8798e-01, -1.7661e-01, -1.231e-01, 2.042e-01, -1.4181e-01, 6.2949e-02),
    11: (-5.1238, 3.98e-02, -2.4143e-01, 4e-01, -2.9144e-01, 7.8185e-02, 6.868e-03, -4.5421e-03),
    12: (-4.1339, -3.9836e-01, 6.7376e-01, -9.4006e-01, 8.5471e-01, -4.1395e-01, 9.8627e-02, -9.1234e-03),
    13: (-7.6767, -1.175e-01, 4.1003e-02, -1.3285e-02, 3.9961e-03, -7.3928e-04, 7.006e-05, -2.628e-06),
    14: (-4.41, -7.6718e-02, 3.0062e-02, -9.8481e-03, 2.1527e-03, -2.9146e-04, 2.1698e-05, -6.6509e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11619804B2/embodiment-8")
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
