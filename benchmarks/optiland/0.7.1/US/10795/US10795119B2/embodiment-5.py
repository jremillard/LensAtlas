"""US10795119B2/embodiment-5: wide-angle lens, 6 elements, 2.35 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.35 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-50.0, 0.254, (1.545, 56.1)),  # 1
    (2.14, 0.738, None),
    (INF, -0.062, None),  # 3: stop
    (2.794, 0.891, (1.545, 56.1)),
    (-2.481, 0.233, None),  # 5
    (22.002, 0.23, (1.639, 23.5)),
    (2.82, 0.035, None),
    (2.278, 0.515, (1.544, 56)),
    (2.51, 0.247, None),
    (4.761, 0.959, (1.544, 56)),  # 10
    (-1.227, 0.262, None),
    (2.03, 0.461, (1.66, 20.4)),
    (0.894, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.507, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, 3.3675e-01, -3.7536e-01, 3.7413e-01, -2.7205e-01, 1.1971e-01, -2.9104e-02, 3.0227e-03, 0.0, 0.0),
    2: (-28.392, 8.2834e-01, -1.0824e+00, 1.8488e+00, -1.7967e+00, 9.5837e-01, -2.0887e-01, 0.0, 0.0, 0.0),
    4: (3.7888, -1.7205e-02, 5.9292e-02, -4.8209e-01, 1.0399e+00, -1.1188e+00, 2.3467e-01, 0.0, 0.0, 0.0),
    5: (3.767, -1.2924e-01, -1.5937e-02, 3.2048e-01, -8.1146e-01, 8.779e-01, -3.9033e-01, 0.0, 0.0, 0.0),
    6: (-0.000000000000016362, -1.7503e-01, -3.0365e-01, 8.2927e-01, -1.1806e+00, 7.6868e-01, -1.9015e-01, 0.0, 0.0, 0.0),
    7: (-1.0, -2.3161e-01, 1.4948e-01, 6.8567e-02, -1.9308e-01, 1.2092e-01, -2.5303e-02, 0.0, 0.0, 0.0),
    8: (-29.412, -1.4168e-01, 1.5313e-01, -3.4442e-02, -3.8875e-02, 2.7216e-02, -4.0929e-03, -4.7871e-04, 0.0, 0.0),
    9: (-25.968, -1.2541e-01, 4.2548e-02, -2.3825e-02, -1.5638e-02, 2.1124e-02, -5.9484e-03, 4.5696e-04, 0.0, 0.0),
    10: (0.43273, -4.8543e-03, -1.7713e-02, 5.1686e-02, -5.2077e-02, 2.5132e-02, -6.2753e-03, 6.1594e-04, 0.0, 0.0),
    11: (-1.6647, 1.8379e-01, -2.5959e-01, 2.9012e-01, -1.6165e-01, 4.2553e-02, -1.8063e-03, -1.9464e-03, 4.9371e-04, -3.9391e-05),
    12: (-0.70646, -1.0587e-01, -2.0649e-01, 2.828e-01, -1.8072e-01, 6.3599e-02, -1.2784e-02, 1.4469e-03, -8.5224e-05, 2.0214e-06),
    13: (-1.0482, -4.2095e-01, 2.4885e-01, -1.0696e-01, 3.1806e-02, -6.5201e-03, 9.0248e-04, -8.0281e-05, 4.1244e-06, -9.2402e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795119B2/embodiment-5")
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
