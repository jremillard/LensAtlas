"""US10222588B1/embodiment-1: miniature camera lens, 7 elements, 3.966 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.966 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (4.337, 0.18, (1.7225, 29.23)),
    (2.819, 0.102, None),
    (3.022, 0.563, (1.5445, 55.99)),
    (-12.23, 0.03, None),  # 5
    (6.029, 0.237, (1.6713, 19.24)),
    (5.421, 0.433, None),
    (10.959, 0.456, (1.6713, 19.24)),
    (4.656, 0.341, None),
    (-10.292, 1.049, (1.5352, 56.12)),  # 10
    (-1.043, 0.02, None),
    (7.355, 0.533, (1.7, 54)),
    (4.871, 0.1, None),
    (4.759, 0.372, (1.5352, 56.12)),
    (1.122, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.548, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.42715, -2.4814e-02, -2.7636e-03, 7.4997e-03, 3.8831e-03, -4.9741e-03, 1.7478e-03, 0.0),
    3: (-2.1315, -1.5635e-02, -4.2259e-03, 1.1382e-02, 7.0792e-03, -5.2343e-03, 4.7241e-03, 0.0),
    4: (-5.6787, -1.7129e-02, -2.5121e-02, -2.3176e-02, 7.6091e-04, 1.2345e-02, -1.359e-02, 0.0),
    5: (119.6, -6.9633e-02, -1.6762e-02, -9.0831e-03, 9.5403e-04, 1.3878e-03, -3.8679e-03, 6.3569e-04),
    6: (0.0, -5.6066e-03, 6.582e-03, 4.3951e-03, -5.2151e-03, -4.114e-04, 1.6653e-05, -4.6339e-04),
    7: (0.0, 1.3863e-03, 1.0381e-02, 3.4509e-03, -1.4365e-03, -3.417e-03, 4.7535e-04, -6.7897e-04),
    8: (3.5652, -1.0867e-01, -1.0756e-02, -1.012e-02, 8.1963e-03, 6.7296e-03, 1.0323e-03, -2.234e-03),
    9: (8.0364, -7.2325e-02, -6.4626e-03, -5.4103e-04, -9.176e-04, 1.9378e-04, 0.0, 0.0),
    10: (1.7462, 1.3745e-03, 1.5277e-02, -8.412e-03, -1.6569e-04, 4.3984e-04, 0.0, 0.0),
    11: (-2.9699, -7.0584e-02, 1.9034e-02, -1.7989e-03, 6.496e-04, 0.0, 0.0, 0.0),
    12: (7.9781, -2.1212e-02, 1.6313e-03, 4.7946e-05, -2.485e-05, 0.0, 0.0, 0.0),
    13: (-0.99746, -1.7351e-03, -1.9607e-05, -4.6123e-06, -2.0383e-06, 0.0, 0.0, 0.0),
    14: (-0.86392, 8.4117e-05, -2.6356e-04, -1.331e-05, 2.4267e-06, 0.0, 0.0, 0.0),
    15: (-4.9482, -1.0799e-02, 1.9886e-03, -2.0536e-04, 8.1797e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10222588B1/embodiment-1")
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
