"""US11099358B2/embodiment-3: wide-angle lens, 6 elements, 2.16 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.16 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.125, 0.244, (1.545, 56.1)),  # 1
    (2.192, 0.482, None),
    (INF, -0.012, None),  # 3: stop
    (3.251, 0.741, (1.545, 56.1)),
    (-1.297, 0.005, None),  # 5
    (INF, 0.101, None),
    (9.833, 0.2, (1.639, 23.5)),
    (1.728, 0.116, None),
    (8.045, 1.399, (1.545, 56.1)),
    (-0.896, 0.067, None),  # 10
    (80.405, 0.255, (1.639, 23.3)),
    (8.893, 0.322, None),
    (-11.248, 0.23, (1.582, 30.2)),
    (1.15, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.141, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (15.636, 4.0841e-01, -4.2808e-01, 6.5105e-01, -6.9813e-01, 4.8785e-01, -1.7642e-01, 0.0, 0.0, 0.0),
    2: (5.7058, 5.5851e-01, -7.039e-02, -1.0826e+00, 5.0779e+00, -4.6228e+00, 5.4786e-01, -3.4633e-15, 0.0, 0.0),
    4: (-7.4523, 2.4646e-02, -6.8656e-02, -3.2364e-02, -4.1944e-01, -8.7357e-11, 0.0, 0.0, 0.0, 0.0),
    5: (-1.3897, -6.1542e-03, -1.737e-01, -4.5024e-01, 9.584e-01, -8.0398e-01, 3.1247e-04, 0.0, 0.0, 0.0),
    7: (-20.058, -3.2244e-01, 7.5848e-01, -1.9737e+00, 3.0299e+00, -2.8635e+00, 1.2539e+00, -2.2626e-12, 0.0, 0.0),
    8: (-3.4889, -3.5304e-01, 8.7392e-01, -1.5831e+00, 1.859e+00, -1.2532e+00, 3.6514e-01, 1.7405e-05, 0.0, 0.0),
    9: (42.604, 8.1778e-03, 3.9849e-02, -1.3472e-01, 2.4203e-01, -2.2464e-01, 9.4373e-02, -1.358e-02, 0.0, 0.0),
    10: (-1.3012, 2.1389e-01, -6.0693e-02, -1.9202e-01, 2.5361e-01, -1.555e-01, 5.377e-02, -7.6137e-03, 0.0, 0.0),
    11: (-90.475, -4.4793e-01, 1.5498e+00, -2.4504e+00, 2.2426e+00, -1.3031e+00, 4.3193e-01, -6.2258e-02, 0.0, 0.0),
    12: (-87.748, -5.3725e-01, 1.4563e+00, -1.7295e+00, 1.1438e+00, -4.673e-01, 1.218e-01, -1.9861e-02, 1.855e-03, -7.6008e-05),
    13: (13.487, -1.1062e-01, -2.7528e-02, 8.1728e-02, -4.4483e-02, 1.2216e-02, -1.8858e-03, 1.5663e-04, -5.48e-06, 0.0),
    14: (-0.86854, -3.5093e-01, 1.5144e-01, -2.7372e-02, -1.4571e-02, 1.1327e-02, -3.4191e-03, 5.452e-04, -4.492e-05, 1.502e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099358B2/embodiment-3")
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
