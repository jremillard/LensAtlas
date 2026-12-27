"""US9223114B2/embodiment-5: wide-angle lens, 5 elements, 2.4 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.4 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.593, 0.34, (1.544, 55.9)),  # 1
    (3.27, 0.134, None),
    (INF, 0.177, None),  # 3: stop
    (-32.164, 0.331, (1.544, 55.9)),
    (-17.339, 0.05, None),  # 5
    (1.908, 0.236, (1.544, 55.9)),
    (2.12, 0.204, None),
    (-2.732, 0.826, (1.544, 55.9)),
    (-0.972, 0.03, None),
    (1.514, 0.563, (1.65, 21.4)),  # 10
    (0.782, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.8518, -1.1491e-02, 6.9009e-01, -3.4472e+00, 8.6285e+00, -1.1351e+01, 5.5859e+00, 0.0),
    2: (1.6657, -3.4212e-02, 1.9009e-02, -1.0099e+00, 2.2205e+00, -4.8591e+00, 4.9804e+00, 0.0),
    4: (-70.0, 2.2715e-03, -7.674e-01, 1.0166e+00, -1.609e+00, 2.9565e+00, -8.8194e+00, 0.0),
    5: (-1.0, -1.7789e-01, -9.2186e-01, 5.8108e+00, -1.9353e+01, 3.4647e+01, -3.1628e+01, 1.1506e+01),
    6: (-9.2978, -3.8017e-01, 2.2958e-01, -1.0056e+00, 1.8879e+00, -1.2728e+00, 3.122e-01, -3.7968e-02),
    7: (-0.1761, -1.3521e-01, -2.7973e-01, 4.8745e-01, -4.7526e-01, 3.4418e-01, -2.6183e-01, 8.7605e-02),
    8: (-30.0, 1.3762e-01, -3.032e-01, 5.3275e-01, -4.6642e-01, 1.2412e-01, 1.8066e-02, -7.9881e-03),
    9: (-1.1296, 1.514e-01, -4.1634e-01, 6.0204e-01, -5.9194e-01, 4.0023e-01, -1.4625e-01, 2.0994e-02),
    10: (-0.37484, -3.0961e-01, 9.1606e-03, 2.5548e-02, 6.6908e-03, -8.5672e-03, -2.3554e-03, 1.42e-03),
    11: (-3.3283, -1.3591e-01, 4.8657e-02, -9.5843e-03, 4.8556e-04, 3.1121e-05, 1.3461e-07, -2.073e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9223114B2/embodiment-5")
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
