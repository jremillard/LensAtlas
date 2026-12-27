"""US10606035B2/embodiment-2: miniature camera lens, 7 elements, 3.85 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.85 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.779, 0.35, (1.603, 28.5)),  # 1
    (2.356, 0.379, None),
    (INF, -0.3, None),  # 3: stop
    (1.751, 0.66, (1.544, 55.9)),
    (-8.227, 0.05, None),  # 5
    (-95.285, 0.236, (1.584, 28.2)),
    (6.421, 0.392, None),
    (6.655, 0.268, (1.669, 19.5)),
    (4.972, 0.262, None),
    (-4.111, 0.714, (1.544, 55.9)),  # 10
    (-1.522, 0.05, None),
    (3.687, 0.35, (1.669, 19.5)),
    (2.885, 0.741, None),
    (3.321, 0.37, (1.544, 55.9)),
    (1.37, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.416, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.011832, -4.1736e-02, 1.8169e-02, -1.1329e-02, 7.2727e-03, -2.9688e-03, 3.8863e-04, 0.0),
    2: (-2.846, -1.2985e-01, 1.2839e-01, -6.5451e-02, 1.8842e-02, 6.21e-03, -4.5619e-03, 0.0),
    4: (-1.2663, -1.1033e-01, 1.0797e-01, -8.0246e-02, 4.6488e-02, -1.058e-02, 0.0, 0.0),
    5: (-85.581, -7.7399e-02, 9.3741e-02, -8.4426e-02, 3.0745e-02, 9.5701e-03, -6.6896e-03, 0.0),
    6: (90.0, -5.2046e-02, 1.7952e-01, -1.5553e-01, 5.4456e-02, 1.0034e-02, -9.5752e-03, 0.0),
    7: (-67.906, -2.049e-02, 1.1868e-01, -1.8256e-01, 1.6948e-01, -1.0509e-01, 2.7778e-02, 0.0),
    8: (-85.892, -1.8744e-01, 2.3088e-01, -7.5285e-01, 1.2464e+00, -1.1716e+00, 5.7318e-01, -1.0891e-01),
    9: (-5.6703, -1.8476e-01, 2.2204e-01, -4.375e-01, 5.0265e-01, -3.4037e-01, 1.2956e-01, -2.0234e-02),
    10: (-4.1083, -9.5215e-02, 1.9771e-01, -2.3022e-01, 1.1735e-01, -2.0755e-02, 0.0, 0.0),
    11: (-0.90339, -8.4679e-02, 2.5379e-01, -3.707e-01, 3.1428e-01, -1.5951e-01, 4.4924e-02, -5.2191e-03),
    12: (-76.196, 8.3328e-02, -8.4535e-02, 3.4577e-02, -9.1535e-03, 1.2269e-03, -5.5112e-05, 0.0),
    13: (-0.063738, -3.4205e-02, -1.1016e-02, 4.5891e-03, -1.4026e-03, 2.9046e-04, -3.0929e-05, 1.2453e-06),
    14: (-1.4319, -2.0385e-01, 5.4134e-02, -1.1112e-02, 2.5722e-03, -4.2594e-04, 3.6843e-05, -1.2511e-06),
    15: (-2.6409, -1.6552e-01, 7.9844e-02, -2.7876e-02, 5.9289e-03, -7.272e-04, 4.6554e-05, -1.1769e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606035B2/embodiment-2")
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
