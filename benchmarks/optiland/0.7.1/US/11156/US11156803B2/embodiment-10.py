"""US11156803B2/embodiment-10: miniature camera lens, 6 elements, 3.46 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.46 / 2.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.306, None),  # 1: stop
    (1.253, 0.478, (1.534, 55.9)),
    (4.028, 0.048, None),
    (5.165, 0.226, (1.669, 19.4)),
    (2.804, 0.191, None),  # 5
    (INF, 0.064, None),
    (8.094, 0.294, (1.534, 55.9)),
    (11.801, 0.18, None),
    (-20.561, 0.266, (1.566, 37.4)),
    (-200.0, 0.287, None),  # 10
    (2.631, 0.421, (1.544, 56)),
    (-13.592, 0.606, None),
    (-2.458, 0.401, (1.534, 55.9)),
    (2.968, 0.12, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.42463, -2.631e-02, -4.0908e-02, 2.1525e-01, -9.1692e-01, 1.4819e+00, -9.698e-01, 0.0, 0.0, 0.0),
    3: (-10.092, -2.8506e-01, 5.5406e-01, -3.8216e-01, 8.4848e-02, -2.0002e-01, 0.0, 0.0, 0.0, 0.0),
    4: (-99.0, -2.4297e-01, 6.2894e-01, 5.9636e-02, -1.4904e+00, 1.9609e+00, -9.6488e-01, 0.0, 0.0, 0.0),
    5: (-10.083, -4.9856e-02, 5.076e-01, -2.0302e-01, -5.7692e-01, 1.0266e+00, 0.0, 0.0, 0.0, 0.0),
    7: (48.504, -2.378e-01, 3.5219e-01, -2.452e+00, 8.0226e+00, -1.3603e+01, 9.0793e+00, 0.0, 0.0, 0.0),
    8: (70.731, -1.6532e-01, -5.5721e-01, 4.1902e+00, -1.7101e+01, 3.8077e+01, -4.8282e+01, 3.2014e+01, -8.2481e+00, 0.0),
    9: (-36.733, -3.3855e-01, 6.9597e-01, -1.9851e+00, 4.8599e+00, -8.2212e+00, 7.9856e+00, -3.8788e+00, 7.097e-01, 0.0),
    10: (-6.7133, -3.9458e-01, 3.0789e-01, 2.8518e-01, -1.2664e+00, 1.8988e+00, -1.4204e+00, 5.2592e-01, -7.9426e-02, 1.1303e-03),
    11: (-20.435, -6.445e-02, -1.6139e-01, 3.0568e-01, -2.913e-01, 8.4509e-02, 4.7859e-02, -4.029e-02, 1.0339e-02, -9.3205e-04),
    12: (18.796, 1.2797e-02, -1.6657e-01, 3.2934e-01, -3.658e-01, 2.3242e-01, -8.5976e-02, 1.8242e-02, -2.0412e-03, 9.2185e-05),
    13: (-2.1274, -3.5347e-01, 3.7975e-01, -2.3251e-01, 1.0312e-01, -3.2553e-02, 6.9054e-03, -9.2251e-04, 6.9773e-05, -2.2744e-06),
    14: (-32.364, -1.987e-01, 1.7923e-01, -1.0727e-01, 4.1125e-02, -1.0082e-02, 1.5278e-03, -1.3325e-04, 5.7544e-06, -8.0588e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11156803B2/embodiment-10")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
