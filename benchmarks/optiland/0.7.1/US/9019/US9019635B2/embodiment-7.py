"""US9019635B2/embodiment-7: miniature camera lens, 6 elements, 4.69 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.69 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.691, 0.712, (1.544, 55.9)),  # 1
    (136.205, 0.03, None),
    (INF, 0.07, None),  # 3: stop
    (-14.958, 0.226, (1.634, 23.8)),
    (5.045, 0.504, None),  # 5
    (-74.959, 0.275, (1.64, 23.3)),
    (-36.002, 0.516, None),
    (-1.687, 0.25, (1.543, 56.5)),
    (-1.868, 0.08, None),
    (8.208, 1.1, (1.544, 55.9)),  # 10
    (-1.307, 0.237, None),
    (-1.263, 0.451, (1.535, 55.7)),
    (4.07, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.453, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.4093, -7.8953e-03, -1.9666e-03, -2.6337e-04, -1.4661e-02, 1.6578e-02, -9.2532e-03),
    2: (-30.0, -2.7536e-02, 4.1138e-02, -1.4337e-02, -3.7435e-02, 3.569e-02, -1.0374e-02),
    4: (-1.133, -3.3415e-02, 1.2801e-01, -9.9483e-02, 1.3631e-02, 3.1229e-02, -9.1951e-03),
    5: (-14.431, 7.3484e-04, 1.0456e-01, -8.633e-02, 3.4419e-02, 7.5981e-03, 3.6162e-03),
    6: (-1.0, -1.5355e-01, -3.3574e-02, 6.1608e-04, -4.4864e-04, -1.9669e-02, 1.6618e-02),
    7: (-1.0, -1.0167e-01, -3.259e-02, 2.7856e-02, -7.449e-03, -6.0925e-03, 7.0214e-03),
    8: (-0.90597, 2.0206e-01, -1.7001e-01, 1.4244e-01, -7.8214e-02, 2.3375e-02, -3.0672e-03),
    9: (-1.128, 1.1144e-01, -5.9298e-02, 4.5122e-02, -2.0651e-02, 4.6702e-03, -4.4968e-04),
    10: (-1.0, -8.7042e-02, 4.5795e-02, -1.7405e-02, 3.31e-03, -1.0685e-04, -2.7258e-05),
    11: (-2.6499, -1.2594e-02, -1.8675e-03, 9.6591e-03, -4.2979e-03, 7.6693e-04, -4.9771e-05),
    12: (-3.5593, -5.9352e-03, 6.8493e-03, -9.7057e-04, 2.0446e-05, 6.0885e-06, -3.8619e-07),
    13: (-4.7442, -2.5965e-02, 4.809e-03, -8.283e-04, 8.7227e-05, -5.3517e-06, 1.5544e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019635B2/embodiment-7")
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
