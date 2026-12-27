"""US9671588B2/embodiment-7: miniature camera lens, 6 elements, 3.68 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.68 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.173, None),  # 1: stop
    (1.899, 0.3, (1.544, 55.9)),
    (1.846, 0.116, None),
    (2.3, 0.554, (1.544, 55.9)),
    (-4.035, 0.081, None),  # 5
    (-38.337, 0.24, (1.633, 23.4)),
    (2.79, 0.286, None),
    (3.425, 0.258, (1.633, 23.4)),
    (3.34, 0.364, None),
    (-9.692, 0.867, (1.544, 55.9)),  # 10
    (-0.942, 0.05, None),
    (2.933, 0.458, (1.53, 55.8)),
    (0.72, 0.75, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.517, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.95669, -3.9422e-02, 3.6432e-03, -5.6239e-03, -1.5854e-02, 1.51e-04, -2.9618e-12, -3.0325e-13),
    3: (-2.2189, -9.3177e-02, 2.3632e-02, -6.4246e-02, 1.5019e-02, -7.1739e-04, 4.2165e-12, 5.8639e-13),
    4: (-9.9136, 1.0236e-02, -6.0008e-02, -3.4128e-02, 1.8394e-02, -3.5962e-04, -8.4906e-04, -1.3039e-12),
    5: (-59.386, -1.3459e-02, -1.9883e-01, 1.7984e-01, -5.9817e-02, 3.851e-04, 3.1939e-04, 2.4245e-12),
    6: (90.0, 1.2391e-01, -4.3066e-01, 4.4249e-01, -2.0518e-01, 4.0032e-02, 5.3024e-05, 1.5149e-04),
    7: (3.4245, -8.7816e-03, -1.2269e-01, 1.0769e-01, -5.6384e-02, 1.0816e-02, 5.684e-06, -2.1479e-05),
    8: (-47.361, -5.3418e-02, -2.5685e-02, 6.2631e-03, 1.1778e-02, -5.2422e-03, -2.5121e-06, -6.5874e-06),
    9: (-20.709, -9.5577e-02, 2.3691e-02, -1.9846e-02, -1.2449e-02, 2.2092e-02, -5.6189e-03, -9.2016e-06),
    10: (-4.6097, 7.8529e-02, -1.2547e-01, 1.3612e-01, -9.6794e-02, 3.6505e-02, -5.4061e-03, -1.4484e-04),
    11: (-5.6391, -1.0613e-01, 1.285e-01, -1.2213e-01, 9.4158e-02, -4.0036e-02, 8.2931e-03, -6.6813e-04),
    12: (0.14561, -2.1438e-01, 7.8166e-02, -2.2919e-02, 8.2159e-03, -2.2675e-03, 3.2862e-04, -1.873e-05),
    13: (-4.5463, -8.937e-02, 3.4161e-02, -1.0138e-02, 1.9611e-03, -2.3819e-04, 1.6232e-05, -4.4817e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671588B2/embodiment-7")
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
