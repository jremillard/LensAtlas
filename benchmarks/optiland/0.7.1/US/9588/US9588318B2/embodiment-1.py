"""US9588318B2/embodiment-1: miniature camera lens, 6 elements, 4.98 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.98 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.375, None),  # 1: stop
    (1.696, 0.631, (1.544, 55.9)),
    (14.05, 0.037, None),
    (5.844, 0.25, (1.64, 23.3)),
    (2.356, 0.294, None),  # 5
    (8.136, 0.573, (1.583, 30.2)),
    (101.291, 0.524, None),
    (98.799, 0.429, (1.64, 23.3)),
    (10.168, 0.176, None),
    (4.702, 0.397, (1.583, 30.2)),  # 10
    (5.222, 0.375, None),
    (3.618, 0.921, (1.53, 55.8)),
    (2.102, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.386, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.51033, -1.0237e-02, 8.0727e-03, -6.3498e-02, 1.5468e-01, -2.1392e-01, 1.5039e-01, -4.3678e-02),
    3: (-26.997, -1.3578e-01, 4.2359e-01, -6.9773e-01, 7.0096e-01, -3.899e-01, 8.0313e-02, 1.7898e-03),
    4: (-15.685, -2.0471e-01, 5.5254e-01, -8.716e-01, 8.9773e-01, -5.3162e-01, 1.2824e-01, 6.8476e-14),
    5: (-17.971, 5.8794e-02, 3.0816e-02, -6.2316e-02, 1.1384e-01, -9.0637e-02, 3.3351e-02, 1.219e-13),
    6: (-11.624, -4.3219e-02, 6.1849e-02, -1.8346e-01, 3.3296e-01, -3.4034e-01, 1.8694e-01, -3.9034e-02),
    7: (5.0, -2.4944e-02, -1.8604e-02, 7.6533e-02, -1.7328e-01, 1.9936e-01, -1.1432e-01, 2.7103e-02),
    8: (1.0, -5.8233e-02, 1.3092e-02, 9.4298e-03, -4.5268e-02, 3.2791e-02, -8.8998e-03, 1.1581e-05),
    9: (-10.0, -1.1341e-02, -4.6913e-02, 3.5622e-02, -1.4439e-02, 3.2161e-03, -2.8437e-04, -3.8462e-06),
    10: (-26.156, 1.2883e-01, -1.7239e-01, 9.136e-02, -2.9484e-02, 5.0986e-03, -3.02e-04, -1.0271e-05),
    11: (-90.0, 1.1124e-01, -1.2838e-01, 6.1432e-02, -1.8052e-02, 3.2301e-03, -3.1703e-04, 1.2958e-05),
    12: (-1.5765, -1.3569e-01, 2.1072e-02, 4.0162e-03, -1.7726e-03, 2.4817e-04, -1.6081e-05, 4.052e-07),
    13: (-3.0943, -9.5382e-02, 2.5646e-02, -4.8418e-03, 6.0677e-04, -5.0451e-05, 2.703e-06, -7.0491e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588318B2/embodiment-1")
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
