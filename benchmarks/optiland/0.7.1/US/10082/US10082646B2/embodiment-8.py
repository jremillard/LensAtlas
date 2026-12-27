"""US10082646B2/embodiment-8: wide-angle lens, 6 elements, 2.95 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.95 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (-122.923, 0.27, (1.545, 56)),  # 1
    (-2.636, 0.021, None),
    (INF, 0.079, None),  # 3: stop
    (-9.56, 0.523, (1.544, 55.9)),
    (-4.135, 0.177, None),  # 5
    (2.315, 0.24, (1.65, 21.5)),
    (2.007, 0.378, None),
    (-1.39, 0.28, (1.65, 21.5)),
    (-2.669, 0.03, None),
    (-34.374, 0.795, (1.544, 55.9)),  # 10
    (-0.688, 0.03, None),
    (4.832, 0.474, (1.544, 55.9)),
    (0.675, 0.8, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.421, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (90.0, -1.5397e-01, -1.6559e-01, 5.6988e-01, -7.2005e-01, 4.9544e-01, -1.3695e-01, 0.0),
    2: (-4.8977, -5.7278e-02, 1.2553e-02, 4.9779e-02, -2.0678e-02, -1.2628e-02, 3.4712e-02, 0.0),
    4: (73.161, 1.7361e-01, -2.4553e-01, 8.2249e-01, -2.6285e+00, 4.2749e+00, -3.881e+00, 1.3784e+00),
    5: (8.7121, -1.7487e-01, -5.8192e-02, -8.4121e-03, 7.8603e-01, -2.3542e+00, 2.5811e+00, -1.0489e+00),
    6: (-56.516, 1.253e-01, -1.5973e+00, 3.2717e+00, -4.6417e+00, 4.0116e+00, -1.6284e+00, 2.0761e-01),
    7: (-6.1356, -6.6742e-03, -4.8314e-01, 9.6437e-01, -1.0364e+00, 7.118e-01, -3.1001e-01, 6.2861e-02),
    8: (-6.7306, 4.5852e-02, -5.2451e-01, 1.1793e+00, -9.2683e-01, 2.0381e-01, 7.6958e-02, -3.2052e-02),
    9: (-75.34, -2.8447e-01, 7.2273e-01, -1.54e+00, 1.8989e+00, -1.3606e+00, 5.3986e-01, -8.9862e-02),
    10: (90.0, -1.7413e-01, 4.9341e-01, -6.2134e-01, 4.735e-01, -2.1719e-01, 5.4248e-02, -5.6704e-03),
    11: (-3.4779, -1.3156e-01, -7.2956e-03, 2.8647e-01, -2.4884e-01, 9.3384e-02, -1.6934e-02, 1.2142e-03),
    12: (-36.875, -4.3081e-02, 7.0393e-03, -4.868e-03, 3.7028e-04, 6.2047e-04, -1.6123e-04, 1.1389e-05),
    13: (-5.053, -5.1354e-02, 1.4059e-02, -2.7572e-03, 9.7921e-05, 5.7959e-05, -9.8159e-06, 4.841e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10082646B2/embodiment-8")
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
