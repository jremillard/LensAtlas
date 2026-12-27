"""US9952410B2/embodiment-9: wide-angle lens, 6 elements, 1.26 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.26 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-16.949, 0.997, (1.515, 56.5)),  # 1
    (1.33, 1.831, None),
    (-2.599, 0.817, (1.65, 21.5)),
    (-2.614, 0.908, None),
    (2.541, 0.633, (1.544, 55.9)),  # 5
    (-1.914, -0.167, None),
    (INF, 0.608, None),  # 7: stop
    (-3.149, 0.654, (1.544, 55.9)),
    (-0.94, 0.057, None),
    (-1.611, 0.452, (1.66, 20.4)),  # 10
    (2.493, 0.136, None),
    (-8.583, 0.784, (1.544, 55.9)),
    (-1.73, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.594, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-90.0, 3.216e-03, -3.8705e-04, 2.5306e-05, -6.2921e-07, 0.0, 0.0),
    2: (-0.51301, -4.4469e-02, 1.7093e-02, -8.3735e-03, 1.1275e-03, 0.0, 0.0),
    3: (0.77116, -4.5947e-02, 2.6968e-02, 8.8333e-03, -6.8889e-03, 8.9159e-04, 0.0),
    4: (2.4334, 2.8746e-02, 1.8152e-02, 1.3135e-02, -5.8476e-03, 1.5844e-03, 0.0),
    5: (-20.085, 1.3128e-01, -2.7472e-02, -3.3557e-01, 5.8671e-01, -3.8331e-01, 0.0),
    6: (-11.771, -1.3541e-01, 1.6292e-01, -2.2729e-01, 1.3818e-01, -6.5929e-02, 0.0),
    8: (-33.055, -1.0245e-02, 2.9766e-01, -1.0634e+00, 1.3928e+00, -6.8491e-01, 0.0),
    9: (-1.3269, 8.4733e-01, -1.7688e+00, 1.6301e+00, -6.9056e-01, 5.3425e-02, 0.0),
    10: (-0.027715, 4.4928e-01, -1.2952e+00, 1.2645e+00, -5.2058e-01, -5.8094e-03, 0.0),
    11: (-41.446, 1.3835e-01, -3.0256e-01, 2.9131e-01, -1.4631e-01, 2.7529e-02, 0.0),
    12: (33.974, 3.3432e-01, -2.965e-01, 1.1357e-01, 1.6754e-02, -2.7245e-02, 6.1869e-03),
    13: (-0.51633, 2.0671e-01, -7.3542e-02, 5.3116e-02, -5.2807e-02, 2.71e-02, -4.8275e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952410B2/embodiment-9")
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
