"""US9235027B2/embodiment-2: miniature camera lens, 6 elements, 4 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.349, None),  # 1: stop
    (1.651, 0.557, (1.56, 57)),
    (6.068, 0.094, None),
    (2.675, 0.24, (1.65, 21.4)),
    (1.782, 0.433, None),  # 5
    (-47.223, 0.607, (1.56, 57)),
    (-3.044, 0.258, None),
    (-0.9, 0.341, (1.65, 21.4)),
    (-1.26, 0.072, None),
    (1.61, 0.525, (1.54, 55.7)),  # 10
    (2.828, 0.722, None),
    (-3.005, 0.357, (1.535, 55.7)),
    (INF, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.314, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.01478, 4.9032e-03, 1.9082e-02, -2.5452e-02, 2.8506e-02, -5.913e-03, 2.9778e-03, -5.9196e-03),
    3: (-0.18011, -1.0175e-01, 2.0139e-01, -2.1625e-01, 1.2282e-01, -2.6713e-02, -5.8898e-03, -8.6464e-03),
    4: (-22.245, -7.4047e-02, 1.3186e-01, -1.0099e-01, 1.3265e-02, -1.1533e-02, 4.891e-03, -8.1272e-03),
    5: (-4.262, -3.3117e-02, 1.454e-01, -7.364e-02, 2.2921e-03, 9.433e-03, 3.2469e-03, 4.3347e-03),
    6: (-1.0, -6.595e-02, 1.456e-02, -5.4002e-02, 4.5422e-02, -7.3593e-03, 1.6849e-02, -6.568e-03),
    7: (3.5434, -3.6315e-02, 5.4096e-02, -1.1264e-01, 1.539e-01, -1.2971e-01, 6.7685e-02, -1.3784e-02),
    8: (-2.9319, -3.3635e-03, 2.2015e-02, 7.5854e-03, -2.4113e-03, 1.0288e-04, -1.9964e-04, -7.235e-05),
    9: (-0.95381, 7.4211e-02, -9.5414e-03, 1.394e-02, -3.0872e-03, -2.453e-04, 1.5397e-05, 0.0),
    10: (-9.4558, 3.2637e-02, -1.1573e-01, 8.5548e-02, -3.9192e-02, 1.0096e-02, -1.2821e-03, 6.2221e-05),
    11: (-8.5296, 2.9932e-02, -9.5419e-02, 6.0866e-02, -2.2437e-02, 5.0587e-03, -6.4268e-04, 3.471e-05),
    12: (0.34266, -6.1474e-03, -5.2448e-02, 4.3316e-02, -1.3493e-02, 2.1182e-03, -1.6528e-04, 5.043e-06),
    13: (-1.0, -5.7897e-02, -9.4793e-03, 1.7843e-02, -7.1019e-03, 1.323e-03, -1.1798e-04, 4.0365e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235027B2/embodiment-2")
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
