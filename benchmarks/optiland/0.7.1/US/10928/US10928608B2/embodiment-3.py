"""US10928608B2/embodiment-3: wide-angle lens, 6 elements, 3.52 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.52 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.944, 0.363, (1.545, 56.1)),  # 1
    (7.254, 0.089, None),
    (INF, 0.232, None),  # 3: stop
    (-6.069, 0.524, (1.544, 56)),
    (-1.702, -0.145, None),  # 5
    (INF, 0.175, None),
    (5.606, 0.3, (1.651, 21.1)),
    (2.497, 0.354, None),
    (-8.788, 0.35, (1.642, 22.1)),
    (7.669, 0.134, None),  # 10
    (-8.239, 1.5, (1.544, 56)),
    (-1.009, 0.03, None),
    (2.121, 0.625, (1.534, 55.9)),
    (0.783, 1.05, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.277, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-9.1111, 1.8733e-02, -2.0758e-02, -3.4117e-02, 2.9456e-02, -2.29e-02, 9.7624e-03, 0.0, 0.0, 0.0),
    2: (5.3366, -4.0153e-02, -2.5445e-02, -3.949e-02, 5.8284e-02, -3.2909e-02, 1.3739e-02, 0.0, 0.0, 0.0),
    4: (-27.775, -7.0076e-02, -5.3898e-02, -7.8737e-02, 2.6223e-01, -4.5983e-01, 2.414e-01, 0.0, 0.0, 0.0),
    5: (-0.17528, -3.8641e-02, -7.5708e-03, -6.9962e-02, 6.0595e-02, -2.927e-02, -1.4042e-02, 0.0, 0.0, 0.0),
    7: (-11.574, -1.4239e-01, 6.0459e-02, -1.7315e-01, 2.8295e-01, -3.0333e-01, 1.6678e-01, -3.99e-02, 0.0, 0.0),
    8: (-4.3286, -9.1932e-02, 4.767e-02, -4.0058e-02, 3.4544e-02, -2.0789e-02, 7.0922e-03, -1.1026e-03, 0.0, 0.0),
    9: (-38.985, -1.1758e-01, 1.6651e-01, -2.08e-01, 1.8154e-01, -8.8369e-02, 2.1964e-02, -2.2195e-03, 0.0, 0.0),
    10: (8.2153, -1.802e-01, 1.7835e-01, -1.5205e-01, 8.1854e-02, -2.7897e-02, 5.6824e-03, -5.097e-04, 0.0, 0.0),
    11: (-19.115, -7.2399e-02, -5.5562e-03, 9.3365e-02, -1.2475e-01, 8.2987e-02, -3.0761e-02, 6.5034e-03, -7.3913e-04, 3.5167e-05),
    12: (-4.037, -1.7032e-01, 1.6209e-01, -1.5295e-01, 1.0889e-01, -5.34e-02, 1.7012e-02, -3.2569e-03, 3.3617e-04, -1.4326e-05),
    13: (-2.6843, -1.1199e-01, 5.4246e-02, -2.0054e-02, 5.2089e-03, -9.2331e-04, 1.073e-04, -7.7039e-06, 3.0781e-07, -5.2199e-09),
    14: (-3.2909, -4.9739e-02, 1.9598e-02, -5.7066e-03, 1.1307e-03, -1.4911e-04, 1.2718e-05, -6.6949e-07, 1.9696e-08, -2.4697e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10928608B2/embodiment-3")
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
