"""US9952412B2/embodiment-6: wide-angle lens, 6 elements, 1.71 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.71 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.609, 0.729, (1.545, 56)),  # 1
    (2.342, 0.439, None),
    (5.388, 0.286, (1.671, 19.5)),
    (4.687, 0.069, None),
    (INF, 0.027, None),  # 5: stop
    (6.208, 0.705, (1.544, 55.9)),
    (-1.539, 0.137, None),
    (2.075, 0.578, (1.544, 55.9)),
    (-1.699, 0.04, None),
    (-4.523, 0.291, (1.639, 23.5)),  # 10
    (2.216, 0.838, None),
    (1.183, 0.331, (1.671, 19.5)),
    (1.082, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.31, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.1942, 1.7584e-01, -9.5081e-02, 4.0352e-02, -1.0212e-02, 1.3538e-03, -6.7979e-05, 0.0),
    2: (-89.519, 9.2665e-01, -2.3953e+00, 8.44e+00, -2.0164e+01, 2.8857e+01, -1.6512e+01, 0.0),
    3: (-36.365, -1.0422e-01, 8.183e-02, 1.9484e+00, -6.7716e+00, 4.6116e+00, 0.0, 0.0),
    4: (-66.302, 2.9357e-02, 7.0083e-01, 4.5873e+00, -2.077e+01, 2.2509e+01, 0.0, 0.0),
    6: (90.0, -2.4975e-01, 2.0595e+00, -1.392e+01, 7.9529e+01, -2.4867e+02, 2.9129e+02, 0.0),
    7: (1.7805, -6.9738e-01, 1.7454e+00, -1.7789e+00, -1.305e+00, 5.1017e+00, -4.5167e+00, 0.0),
    8: (-56.603, -1.4643e-01, -8.2396e-01, 5.7298e+00, -1.3446e+01, 1.5763e+01, -8.7088e+00, 1.492e+00),
    9: (-3.7942, 7.8062e-02, -1.3576e+00, 4.7329e+00, -9.0823e+00, 9.2116e+00, -4.0327e+00, 4.1221e-01),
    10: (17.935, 2.3613e-01, -4.3074e-01, 3.0192e-01, -2.1373e-01, -1.7423e+00, 3.2296e+00, -1.4276e+00),
    11: (-23.742, 1.714e-01, 2.3584e-01, -1.2717e+00, 1.8107e+00, -1.2813e+00, 4.6639e-01, -6.9967e-02),
    12: (-6.4888, 3.1267e-02, -3.396e-01, 2.947e-01, -1.225e-01, 2.8884e-02, -3.7904e-03, 2.174e-04),
    13: (-2.3597, -1.6403e-01, -8.0552e-03, 5.8058e-02, -3.4883e-02, 1.0069e-02, -1.4463e-03, 8.1886e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952412B2/embodiment-6")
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
