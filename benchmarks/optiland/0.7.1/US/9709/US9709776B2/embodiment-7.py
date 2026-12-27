"""US9709776B2/embodiment-7: miniature camera lens, 6 elements, 5.32 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.32 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.592, 0.865, (1.535, 55.8)),  # 1
    (15.551, 0.09, None),
    (INF, 0.0, None),  # 3: stop
    (9.569, 0.145, (1.633, 23.4)),
    (2.362, 0.369, None),  # 5
    (312.064, 0.342, (1.53, 55.8)),
    (-20.665, 0.297, None),
    (-1946.05, 0.518, (1.53, 55.8)),
    (-7.303, 1.394, None),
    (9.247, 0.482, (1.514, 56.8)),  # 10
    (1.766, 0.109, None),
    (13.578, 0.593, (1.639, 23.3)),
    (-66.641, 0.23, None),
    (INF, 0.165, (1.517, 64.2)),
    (INF, 0.091, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.025132, 1.0186e-02, -7.0641e-03, 2.9171e-02, -2.5492e-02, 1.4564e-02, 0.0, 0.0),
    2: (85.297, -1.2236e-02, 8.8111e-03, 4.065e-01, -8.3341e-01, 7.6893e-01, -3.0796e-01, 0.0),
    4: (81.337, -1.3874e-01, 3.2515e-01, 2.5039e-01, -1.3843e+00, 1.4322e+00, -5.4095e-01, 0.0),
    5: (-3.0776, -6.7255e-02, 4.3497e-01, -1.5554e-01, -3.3494e-01, 1.7974e-01, 0.0, 0.0),
    6: (-90.0, -3.1413e-02, 1.1386e-01, 2.6692e-01, -5.6639e-01, 4.562e-01, -1.6375e-01, 0.0),
    7: (-71.654, 2.8313e-03, 8.2738e-02, 1.3806e-01, -3.0693e-01, 2.5174e-01, -7.697e-02, 0.0),
    8: (90.0, 1.3249e-03, 2.343e-02, -4.8133e-03, -4.3114e-05, 0.0, 0.0, 0.0),
    9: (30.656, -1.1078e-02, 5.6798e-03, 3.5729e-03, 1.4912e-04, 0.0, 0.0, 0.0),
    10: (-39.272, -1.8675e-01, -6.5742e-02, 1.5379e-01, -8.5753e-02, 1.1999e-02, 6.6836e-03, -2.1514e-03),
    11: (-0.15174, -2.5697e-01, 6.0816e-02, 6.4143e-02, -6.7558e-02, 2.7002e-02, -5.0795e-03, 3.6109e-04),
    12: (54.004, -6.2043e-02, 1.3525e-01, -9.6244e-02, 3.5069e-02, -7.1187e-03, 8.1125e-04, -5.0376e-05),
    13: (90.0, -3.0781e-02, 9.0619e-02, -6.0158e-02, 1.953e-02, -3.486e-03, 3.603e-04, -2.4081e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9709776B2/embodiment-7")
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
