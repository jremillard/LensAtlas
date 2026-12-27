"""US9488802B2/embodiment-6: miniature camera lens, 6 elements, 2.88 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.88 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.427, 0.334, (1.544, 55.9)),  # 1
    (2.766, 0.093, None),
    (INF, -0.008, None),  # 3: stop
    (1.803, 0.314, (1.544, 55.9)),
    (2.674, 0.189, None),  # 5
    (6.182, 0.557, (1.544, 55.9)),
    (-2.763, 0.283, None),
    (-0.717, 0.326, (1.64, 23.3)),
    (-1.451, 0.041, None),
    (3.008, 0.923, (1.544, 55.9)),  # 10
    (-0.883, 0.04, None),
    (2.506, 0.352, (1.544, 55.9)),
    (0.621, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.341, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.8085, -3.9228e-03, 2.3564e-01, -4.2724e-01, 1.1015e-01, 6.0247e-01, -6.0201e-01),
    2: (-30.0, -1.3602e-01, 4.8375e-01, -4.9739e-01, -5.1658e-01, 6.6948e-01, -3.4243e-01),
    3: (-18.951, -1.4581e-01, 2.2475e-01, 5.1629e-01, -1.5021e+00, 6.6943e-01, -3.4243e-01),
    4: (-9.0861, -3.347e-01, 8.3572e-01, -2.0042e+00, 1.8188e+00, 1.4431e-02, -1.9141e+00),
    5: (-1.741, -3.5088e-01, 8.541e-02, 2.1743e-02, -7.3329e-01, 5.8596e-01, 1.1117e-01),
    6: (-27.059, -1.9191e-01, -6.4661e-02, -7.0699e-02, -9.9376e-02, -9.8247e-02, 2.0918e-01),
    7: (2.99, -9.1534e-02, -1.5909e-01, 8.3937e-03, 4.5093e-02, 9.646e-03, -2.4173e-02),
    8: (-1.3919, 3.079e-01, -9.2923e-01, 1.1603e+00, -8.8469e-01, 5.8112e-01, -1.8582e-01),
    9: (-2.0077, 1.2895e-01, -2.7331e-01, 3.141e-01, -2.5029e-01, 1.3273e-01, -2.7679e-02),
    10: (0.021467, -1.5511e-01, 1.3175e-01, -8.2269e-02, 1.2617e-02, -2.0471e-03, 1.3122e-03),
    11: (-6.2136, -3.879e-02, -2.3197e-02, 9.9599e-02, -8.5141e-02, 2.6521e-02, -2.6188e-03),
    12: (-13.254, -1.634e-01, 4.1537e-02, -5.5056e-03, 4.9665e-04, 1.6478e-04, -3.4486e-05),
    13: (-4.3006, -8.9174e-02, 2.5877e-02, -6.3285e-03, 1.1102e-03, -1.273e-04, 7.0526e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488802B2/embodiment-6")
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
