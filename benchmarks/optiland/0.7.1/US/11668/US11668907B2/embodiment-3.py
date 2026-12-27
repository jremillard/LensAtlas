"""US11668907B2/embodiment-3: miniature camera lens, 6 elements, 7.23 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.23 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.848, 1.336, (1.548, 45.8)),  # 1
    (-9.733, -0.055, None),
    (INF, 0.116, None),  # 3: stop
    (-32.457, 0.349, (1.679, 18.4)),
    (5.195, 0.516, None),  # 5
    (8.597, 0.278, (1.534, 55.9)),
    (4.526, 0.19, None),
    (INF, 0.525, None),
    (-3.152, 0.215, (1.562, 44.6)),
    (32.152, 0.891, None),  # 10
    (-4.469, 0.669, (1.669, 19.5)),
    (-2.089, 0.078, None),
    (-1.809, 0.352, (1.544, 56)),
    (-4.945, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.40707, 2.9508e-03, 7.1519e-04, -7.4411e-03, 1.8487e-02, -1.5992e-02, 6.0542e-03, -8.2678e-04, 0.0, 0.0),
    2: (-87.021, -3.8489e-01, 1.1003e+00, -1.4957e+00, 1.1631e+00, -5.2786e-01, 1.334e-01, -1.4999e-02, 0.0, 0.0),
    4: (-39.622, -3.811e-01, 1.2215e+00, -1.5933e+00, 9.9922e-01, -2.0962e-01, -5.3032e-02, 2.1928e-02, 0.0, 0.0),
    5: (1.4195, -1.7886e-02, 3.5488e-01, -2.7501e-01, -2.9254e-01, 6.0044e-01, -2.4256e-01, 0.0, 0.0, 0.0),
    6: (84.078, 1.7436e-01, -8.9254e-02, 1.2049e-01, -9.1247e-01, 1.788e+00, -1.1915e+00, 0.0, 0.0, 0.0),
    7: (22.762, 6.2143e-02, -1.5077e-01, -4.2152e-01, 6.5902e-01, -4.9894e-01, 0.0, 0.0, 0.0, 0.0),
    9: (10.068, -1.6529e-01, -1.2172e+00, 7.8032e+00, -3.5719e+01, 9.4065e+01, -1.4506e+02, 1.176e+02, -3.7396e+01, 0.0),
    10: (-59.65, -1.2976e-01, 7.0954e-02, -5.5296e-01, 1.8273e+00, -3.702e+00, 4.9439e+00, -4.0568e+00, 1.8746e+00, -3.7818e-01),
    11: (-0.87238, -1.5449e-02, 1.2139e-01, -2.5782e-01, 3.3264e-01, -2.5921e-01, 1.2412e-01, -3.6077e-02, 5.9085e-03, -4.245e-04),
    12: (0.040612, -3.0421e-04, 7.8748e-02, -1.2311e-01, 1.0191e-01, -4.4031e-02, 9.7228e-03, -8.6778e-04, 0.0, 0.0),
    13: (-0.18239, 3.1389e-02, -2.1231e-01, 5.6851e-01, -6.5465e-01, 4.2761e-01, -1.6821e-01, 3.9452e-02, -5.0776e-03, 2.7573e-04),
    14: (0.50621, -1.0649e-01, -1.4907e-01, 4.2768e-01, -4.1255e-01, 2.1812e-01, -6.8806e-02, 1.2847e-02, -1.3039e-03, 5.5056e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668907B2/embodiment-3")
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
