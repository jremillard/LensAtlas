"""US10185125B2/embodiment-12: miniature camera lens, 5 elements, 3.43 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.43 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.508, 0.425, (1.545, 56.1)),  # 1
    (4.699, 0.051, None),
    (INF, 0.279, None),  # 3: stop
    (-5.242, 0.402, (1.544, 56)),
    (-1.346, -0.227, None),  # 5
    (INF, 0.257, None),
    (-3.932, 0.23, (1.66, 20.4)),
    (4.778, 0.441, None),
    (-2.595, 0.843, (1.614, 26)),
    (-0.978, 0.373, None),  # 10
    (-4.095, 0.367, (1.614, 26)),
    (1.564, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.214, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.99552, -6.8571e-02, 1.7877e-01, -8.5134e-01, 1.5787e+00, -1.5591e+00, 5.0654e-01, 0.0),
    2: (-22.683, 7.3661e-03, 7.9479e-03, -4.23e-01, 1.0808e+00, -1.5928e+00, 8.7678e-01, 0.0),
    4: (8.1875, -9.9781e-03, -5.6598e-02, 2.1804e-02, -5.1405e-01, 9.9847e-01, -7.0354e-01, 0.0),
    5: (-3.1756, 2.3684e-01, -1.248e+00, 2.5246e+00, -3.5896e+00, 2.9988e+00, -1.175e+00, 0.0),
    7: (-13.56, -1.2656e-01, -6.4076e-01, 1.2979e+00, -1.7033e+00, 1.3054e+00, -4.0931e-01, 0.0),
    8: (-2.0942, -3.7809e-01, 4.637e-01, -8.5211e-01, 1.138e+00, -8.5921e-01, 2.9773e-01, 0.0),
    9: (0.88727, -5.8146e-02, -2.524e-02, 2.7419e-02, -4.0284e-01, 7.1268e-01, -5.4293e-01, 1.5975e-01),
    10: (-0.79216, 1.9872e-01, -1.6609e-01, -9.4639e-03, 1.5877e-01, -1.5484e-01, 6.6089e-02, -1.0526e-02),
    11: (-1.6214, 9.4978e-02, -3.2877e-01, 3.1783e-01, -1.6013e-01, 4.469e-02, -6.4793e-03, 3.8045e-04),
    12: (-1.7177, -2.0712e-01, 9.2478e-02, -2.9082e-02, 6.2639e-03, -9.2236e-04, 8.1823e-05, -3.1269e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185125B2/embodiment-12")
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
