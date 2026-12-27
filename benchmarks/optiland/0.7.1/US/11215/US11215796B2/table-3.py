"""US11215796B2/table-3: miniature camera lens, 5 elements, 3.65 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.65 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.456, None),  # 1: stop
    (1.4479, 0.7878, (1.5, 81.6)),
    (5.9735, 0.1, None),
    (5.9463, 0.21, (2, 19.3)),
    (3.9188, 0.3532, None),  # 5
    (-9.0688, 0.5344, (1.54, 56.1)),
    (-4.6189, 0.4633, None),
    (6.4148, 0.5084, (1.54, 56.1)),
    (-3.9968, 0.4536, None),
    (-500.0, 0.35, (1.54, 55.7)),  # 10
    (1.2334, 0.3903, None),
    (INF, 0.11, (1.52, 64.2)),
    (INF, 0.1391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0887, 3.5149e-03, 1.4944e-02, -3.6422e-02, 7.1458e-02, -7.1723e-02, 3.5097e-02, -2.7815e-03, -3.3078e-03, 0.0),
    3: (29.1902, -9.6885e-02, 1.7893e-02, 3.9323e-01, -1.7563e+00, 4.2179e+00, -6.1901e+00, 5.286e+00, -2.3506e+00, 4.0155e-01),
    4: (29.5668, -1.3203e-01, 1.6232e-01, -1.9683e-01, 4.5768e-01, -8.5785e-01, 7.5392e-01, -2.0389e-01, -3.5052e-02, 0.0),
    5: (4.7073, -7.2662e-02, 1.1754e-01, 9.1201e-02, -6.1013e-01, 1.4707e+00, -1.9194e+00, 1.241e+00, -2.4023e-01, 0.0),
    6: (86.4881, -1.0417e-01, -1.3756e-01, 9.9194e-01, -5.1075e+00, 1.5865e+01, -3.1056e+01, 3.7143e+01, -2.4933e+01, 7.2334e+00),
    7: (14.2283, -9.8311e-02, -3.4731e-02, 1.291e-01, -4.1369e-01, 9.0217e-01, -1.2859e+00, 1.1462e+00, -5.7877e-01, 1.2801e-01),
    8: (-7.3383, -1.1043e-02, -6.1067e-02, 8.1105e-02, -1.5865e-01, 1.8295e-01, -1.2764e-01, 5.4191e-02, -1.2902e-02, 1.3163e-03),
    9: (0.9865, 2.3532e-02, -7.4244e-03, -4.6335e-02, 4.0627e-02, -3.1293e-02, 2.1937e-02, -8.5234e-03, 1.5618e-03, -1.0594e-04),
    10: (-99.0, -5.9019e-01, 6.1809e-01, -5.1371e-01, 2.7875e-01, -8.227e-02, 1.0452e-02, 3.2775e-04, -2.1716e-04, 1.5516e-05),
    11: (-7.6861, -2.2822e-01, 2.2308e-01, -1.5677e-01, 7.4293e-02, -2.326e-02, 4.734e-03, -6.0453e-04, 4.4082e-05, -1.3989e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11215796B2/table-3")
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
