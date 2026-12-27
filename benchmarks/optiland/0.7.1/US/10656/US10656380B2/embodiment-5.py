"""US10656380B2/embodiment-5: wide-angle lens, 7 elements, 3.13 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 3.13 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.416, 0.55, (1.545, 56.1)),  # 1
    (-3.505, 0.036, None),
    (INF, 0.014, None),
    (3.813, 0.416, (1.544, 56)),
    (-13.453, -0.018, None),  # 5
    (INF, 0.069, None),  # 6: stop
    (2.832, 0.201, (1.582, 30.2)),
    (2.207, 0.358, None),
    (60.177, 1.092, (1.544, 56)),
    (-3.674, 0.188, None),  # 10
    (-1.541, 0.3, (1.669, 19.5)),
    (-3.482, 0.035, None),
    (1.935, 0.651, (1.544, 56)),
    (12.835, 0.471, None),
    (1.006, 0.45, (1.544, 56)),  # 15
    (0.79, 0.64, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-3.954, 4.8458e-04, 2.0058e-03, -2.4252e-03, 3.0884e-03, -1.0596e-03, 1.3258e-04, 0.0, 0.0, 0.0),
    2: (-1.622, -4.9379e-02, 1.6657e-01, -2.6618e-01, 2.7509e-01, -1.5398e-01, 3.7039e-02, 0.0, 0.0, 0.0),
    4: (-3.7685, -1.1444e-01, 1.7698e-01, -3.902e-01, 4.7858e-01, -3.0162e-01, 7.6335e-02, 0.0, 0.0, 0.0),
    5: (90.0, -1.384e-02, -5.034e-01, 1.4461e+00, -2.242e+00, 1.8409e+00, -6.2022e-01, 0.0, 0.0, 0.0),
    7: (5.8756, -5.8669e-03, -5.0287e-01, 1.1406e+00, -1.478e+00, 1.0069e+00, -2.9858e-01, 0.0, 0.0, 0.0),
    8: (-4.3802, 4.326e-02, -1.918e-01, 2.7674e-01, -2.1765e-01, 6.805e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-90.0, -2.4352e-02, -4.2985e-02, 1.0093e-01, -1.35e-01, 5.738e-02, 0.0, 0.0, 0.0, 0.0),
    10: (4.8477, -7.6941e-02, -3.3084e-01, 6.5473e-01, -5.4005e-01, 2.4727e-01, -7.0047e-02, 1.0293e-02, 0.0, 0.0),
    11: (-0.047496, -1.4145e-01, -8.2001e-02, 5.0298e-01, -4.362e-01, 1.5739e-01, -2.093e-02, 0.0, 0.0, 0.0),
    12: (-0.039766, -2.4099e-01, 2.433e-01, -1.1951e-01, 3.993e-02, -7.9956e-03, 6.7272e-04, 0.0, 0.0, 0.0),
    13: (-7.2112, 6.8725e-02, -5.1836e-02, 2.2107e-02, -7.8589e-03, 2.0375e-03, -3.5084e-04, 3.8172e-05, -2.3803e-06, 6.4582e-08),
    14: (14.189, 1.4084e-01, -9.9793e-02, 4.4157e-02, -1.4939e-02, 3.6448e-03, -5.9956e-04, 6.1838e-05, -3.5657e-06, 8.707e-08),
    15: (-2.9178, -9.1615e-02, -4.0165e-02, 3.5219e-02, -1.0875e-02, 1.8671e-03, -1.9213e-04, 1.1727e-05, -3.899e-07, 5.4052e-09),
    16: (-2.129, -1.3186e-01, 4.434e-02, -9.096e-03, 9.0034e-04, 9.2558e-06, -1.1873e-05, 1.2203e-06, -5.4188e-08, 9.2247e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656380B2/embodiment-5")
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
