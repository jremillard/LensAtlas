"""US9977222B2/embodiment-8: miniature camera lens, 6 elements, 4 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.284, None),  # 1: stop
    (1.416, 0.498, (1.544, 55.9)),
    (7.133, 0.142, None),
    (99.152, 0.23, (1.639, 23.3)),
    (3.285, 0.166, None),  # 5
    (INF, 0.025, None),
    (3.165, 0.353, (1.544, 55.9)),
    (25.541, 0.269, None),
    (-1.878, 0.346, (1.639, 23.3)),
    (-2.248, 0.22, None),  # 10
    (2.85, 0.396, (1.544, 55.9)),
    (2.608, 0.309, None),
    (2.628, 0.586, (1.535, 55.8)),
    (1.631, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.343, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.17695, 9.8756e-04, -1.5936e-02, 1.4728e-01, -5.1869e-01, 7.1251e-01, -4.2279e-01, 0.0),
    3: (17.512, -1.1498e-01, 2.0778e-01, -4.7627e-01, 7.1777e-01, -8.0996e-01, 3.3622e-01, 0.0),
    4: (-77.637, -2.2474e-01, 7.1535e-01, -1.0876e+00, 1.184e+00, -9.9983e-01, 4.5929e-01, 0.0),
    5: (-46.303, -9.591e-02, 5.6651e-01, -8.7163e-01, 1.2084e+00, -1.2124e+00, 6.676e-01, 0.0),
    7: (-0.72258, -2.1066e-01, 8.5208e-02, -1.5912e-01, 3.2383e-01, -5.7054e-01, 4.6527e-01, 0.0),
    8: (33.789, -8.9908e-03, -3.3269e-01, 8.5564e-01, -1.7581e+00, 2.1915e+00, -1.4237e+00, 4.0592e-01),
    9: (-2.1587, 1.1245e-01, -3.0923e-01, 5.4807e-01, -6.4125e-01, 5.0357e-01, -1.7917e-01, 0.0),
    10: (-3.1745, 8.0193e-02, -3.7827e-01, 7.2234e-01, -7.9971e-01, 6.0423e-01, -2.6526e-01, 4.7778e-02),
    11: (-1.782, 1.5377e-02, -2.6266e-01, 2.421e-01, -1.1859e-01, 1.7238e-02, 5.0242e-03, -1.2477e-03),
    12: (-26.644, 9.8352e-02, -2.3128e-01, 1.8205e-01, -8.8035e-02, 2.4477e-02, -3.4206e-03, 1.8008e-04),
    13: (-0.001506, -3.3969e-01, 1.3597e-01, -3.5395e-02, 9.1118e-03, -1.9642e-03, 2.4173e-04, -1.2018e-05),
    14: (-1.0107, -2.8929e-01, 1.4994e-01, -6.6024e-02, 2.047e-02, -3.8702e-03, 3.9141e-04, -1.6058e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977222B2/embodiment-8")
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
