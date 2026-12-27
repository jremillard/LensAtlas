"""US10895718B2/embodiment-1: wide-angle lens, 7 elements, 3.91 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.91 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.806, 0.247, (1.562, 44.6)),  # 1
    (-2.821, 0.013, None),
    (1.74, 0.343, (1.544, 56)),
    (2.726, 0.16, None),
    (INF, 0.237, None),  # 5: stop
    (-25.81, 0.73, (1.544, 56)),
    (-2.487, 0.37, None),
    (-2.705, 0.361, (1.686, 18.4)),
    (-6.243, 0.339, None),
    (-2.674, 0.468, (1.584, 28.2)),  # 10
    (-8.195, 0.058, None),
    (3.005, 0.733, (1.544, 56)),
    (-2.342, 0.223, None),
    (1.951, 0.452, (1.544, 56)),
    (0.848, 0.72, None),  # 15
    (INF, 0.135, (1.517, 64.2)),
    (INF, 0.437, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-25.068, 1.9894e-02, 1.1238e-03, 1.2086e-03, -2.0242e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-27.059, 1.5688e-02, 1.5002e-02, -6.1766e-03, 2.6555e-03, -3.6555e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-1.083, -3.8563e-02, 4.4485e-02, -1.9393e-02, 3.5275e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.646, -1.1376e-01, 8.9361e-02, -7.604e-02, 2.2189e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-99.0, -4.7625e-02, -1.9445e-02, -1.2559e-02, -9.2208e-03, -5.296e-03, 0.0, 0.0, 0.0, 0.0),
    7: (0.77409, -6.7028e-02, -5.3146e-03, -4.6376e-03, 4.9868e-03, -4.4257e-03, 0.0, 0.0, 0.0, 0.0),
    8: (1.3137, -9.7815e-02, -3.509e-02, 8.1297e-02, -5.8548e-02, 3.2382e-02, -7.7288e-03, 0.0, 0.0, 0.0),
    9: (4.9967, -4.488e-02, 7.3319e-02, -1.5216e-01, 1.7618e-01, -1.2359e-01, 5.2011e-02, -1.1913e-02, 1.1516e-03, 0.0),
    10: (-13.053, -1.093e-01, 2.7558e-01, -3.0963e-01, 1.92e-01, -7.0108e-02, 1.3837e-02, -1.1217e-03, 0.0, 0.0),
    11: (-1.0993, -2.3913e-01, 2.5564e-01, -1.8776e-01, 9.4437e-02, -3.1025e-02, 6.3397e-03, -7.2575e-04, 3.5276e-05, 0.0),
    12: (-22.425, 7.5227e-02, -2.5146e-02, -1.6122e-02, 1.2646e-02, -3.9904e-03, 7.0193e-04, -7.0807e-05, 3.8174e-06, -8.5229e-08),
    13: (-3.4716, 3.669e-01, -2.3869e-01, 8.6728e-02, -2.079e-02, 3.3191e-03, -3.4334e-04, 2.1888e-05, -7.7679e-07, 1.1684e-08),
    14: (-0.90176, -1.3281e-01, 1.8979e-02, -1.8706e-03, 5.4261e-04, -1.2967e-04, 1.6145e-05, -1.0923e-06, 3.8755e-08, -5.6906e-10),
    15: (-3.4617, -7.0342e-02, 2.0143e-02, -5.7592e-03, 1.3118e-03, -1.9372e-04, 1.7556e-05, -9.4728e-07, 2.8066e-08, -3.5301e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895718B2/embodiment-1")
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
