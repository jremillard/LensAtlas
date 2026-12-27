"""US9557530B2/embodiment-3: miniature camera lens, 6 elements, 3.3 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.3 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.242, 0.333, (1.544, 55.9)),  # 1
    (2.612, 0.052, None),
    (INF, 0.08, None),  # 3: stop
    (1.383, 0.245, (1.544, 55.9)),
    (1.61, 0.065, None),  # 5
    (1.538, 0.225, (1.544, 55.9)),
    (1.931, 0.286, None),
    (-114.374, 0.693, (1.544, 55.9)),
    (-1.139, 0.072, None),
    (-0.713, 0.474, (1.639, 23.5)),  # 10
    (-1.399, 0.035, None),
    (1.556, 0.884, (1.535, 55.7)),
    (1.236, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.707, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.75347, -4.321e-02, 2.3746e-02, -1.174e-01, 1.7877e-01, -1.7396e-01, 5.0878e-02, -6.0168e-08),
    2: (-17.808, -1.2931e-01, -3.6051e-02, 5.4378e-03, 2.5162e-01, -5.3835e-01, 3.2564e-01, 4.1672e-10),
    4: (-3.6468, -4.6417e-02, -5.5656e-02, -2.4889e-01, 2.3123e-01, 2.9077e-01, -4.0315e-01, -3.0448e-06),
    5: (1.8147, -2.7617e-01, 1.4464e-01, -7.6965e-01, 3.4957e-01, 8.0385e-01, -7.8186e-01, -9.0497e-07),
    6: (1.2361, -3.8544e-01, 2.7644e-01, -8.6328e-01, 1.0811e+00, -5.9833e-01, 8.9531e-02, 1.3144e-02),
    7: (-6.4641, -3.1241e-02, -4.4831e-02, -2.2479e-01, 6.9417e-01, -6.8066e-01, 2.0453e-01, -1.771e-02),
    8: (20.0, -4.5075e-02, -7.6487e-02, 1.4712e-01, -2.6982e-01, -1.5778e-02, 5.6279e-01, -3.9628e-01),
    9: (-6.6185, -1.9083e-01, 1.2441e-02, -4.4735e-02, 1.0921e-01, -5.6461e-02, 1.0965e-02, -6.5371e-04),
    10: (-4.982, -2.3994e-01, 6.3469e-01, -1.4894e+00, 2.1897e+00, -1.7459e+00, 7.127e-01, -1.2578e-01),
    11: (-14.934, -3.815e-01, 7.9716e-01, -1.0276e+00, 8.5482e-01, -4.0602e-01, 9.92e-02, -9.6715e-03),
    12: (-0.34139, -4.947e-01, 4.4669e-01, -3.9405e-01, 2.3698e-01, -8.2845e-02, 1.5247e-02, -1.1599e-03),
    13: (-3.927, -1.0692e-01, 5.6421e-02, -2.5291e-02, 7.5999e-03, -1.4531e-03, 1.5923e-04, -7.539e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557530B2/embodiment-3")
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
