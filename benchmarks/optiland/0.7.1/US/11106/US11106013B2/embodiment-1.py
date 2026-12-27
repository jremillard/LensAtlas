"""US11106013B2/embodiment-1: miniature camera lens, 6 elements, 3.871 mm, f/1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.871 / 1.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.495, None),  # 1: stop
    (1.505, 0.793, (1.53, 74.87)),
    (5.421, 0.094, None),
    (4.858, 0.232, (1.6614, 20.41)),
    (3.187, 0.281, None),  # 5
    (-294.924, 0.43, (1.5445, 55.99)),
    (-272.237, 0.087, None),
    (14.013, 0.353, (1.615, 25.92)),
    (6.876, 0.235, None),
    (5.118, 0.677, (1.5445, 55.99)),  # 10
    (-1.62, 0.146, None),
    (-5.258, 0.402, (1.5352, 56.09)),
    (1.319, 0.527, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.284, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2603, -1.5823e-03, 9.1045e-02, -2.6429e-01, 4.6267e-01, -4.4896e-01, 2.3051e-01, -4.8563e-02),
    3: (17.7442, -4.5632e-02, -9.7414e-02, 3.8735e-01, -6.7211e-01, 6.2629e-01, -3.0279e-01, 5.5646e-02),
    4: (10.1909, -1.3416e-01, 6.6992e-02, 1.0265e-01, -2.4258e-01, 2.7285e-01, -1.6126e-01, 3.749e-02),
    5: (9.0452, -1.3008e-01, 1.4967e-01, -4.3924e-01, 1.1866e+00, -1.8429e+00, 1.4777e+00, -4.8489e-01),
    6: (499.7631, -1.065e-01, 1.2813e-01, -7.5782e-01, 1.6672e+00, -2.045e+00, 1.3047e+00, -3.2658e-01),
    7: (499.9886, -1.6498e-01, -1.0441e-01, 9.5002e-01, -2.7855e+00, 3.8269e+00, -2.5369e+00, 6.5881e-01),
    8: (-198.0002, -2.343e-01, -1.8075e-03, 7.2829e-01, -1.7738e+00, 2.0133e+00, -1.1093e+00, 2.323e-01),
    9: (10.0976, -2.4798e-01, 1.6629e-01, -8.1908e-02, 2.7925e-02, 1.1594e-02, -1.3845e-02, 3.1103e-03),
    10: (-22.6983, 1.2054e-02, -8.0792e-02, 5.2095e-02, -3.4049e-02, 1.122e-02, -1.8162e-03, 2.389e-04),
    11: (-10.1364, 1.0265e-01, -4.402e-02, -6.5761e-03, 6.3655e-03, -1.3926e-03, 1.1962e-04, -2.4762e-06),
    12: (-1.6976, -1.4917e-01, 8.7889e-02, -2.5964e-02, 6.4946e-03, -1.3922e-03, 1.8707e-04, -1.075e-05),
    13: (-10.0217, -1.2058e-01, 6.733e-02, -2.8106e-02, 7.3096e-03, -1.1408e-03, 1.0151e-04, -4.0217e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106013B2/embodiment-1")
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
