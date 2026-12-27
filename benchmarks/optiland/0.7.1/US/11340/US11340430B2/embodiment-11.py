"""US11340430B2/embodiment-11: miniature camera lens, 9 elements, 7.29 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.29 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.603, None),  # 1: stop
    (2.044, 0.947, (1.542, 62.9)),
    (-43.933, 0.053, None),
    (-22.015, 0.343, (1.65, 21.5)),
    (41.527, 0.057, None),  # 5
    (92.907, 0.3, (1.614, 26)),
    (-24.772, 0.035, None),
    (12.698, 0.221, (1.614, 26)),
    (4.501, 0.266, None),
    (7.759, 0.267, (1.582, 30.2)),  # 10
    (3.532, 0.125, None),
    (INF, 0.31, None),
    (40.204, 0.272, (1.66, 20.4)),
    (6.987, 0.068, None),
    (100.012, 0.339, (1.639, 23.5)),  # 15
    (-14.008, 0.158, None),
    (9.088, 0.398, (1.686, 18.4)),
    (18.265, 1.2, None),
    (-2.689, 0.754, (1.544, 56)),
    (-5.776, 0.4, None),  # 20
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.347, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19856, -3.4051e-04, 1.2835e-04, 7.0058e-04, -1.4911e-03, 8.8376e-04, -1.9339e-04, 0.0),
    3: (0.0, 2.6229e-03, 1.8969e-03, 2.4554e-03, -1.3608e-02, 1.7211e-02, -8.9915e-03, 1.6698e-03),
    4: (0.0, 2.8803e-03, -3.0859e-03, 1.7625e-02, -3.0877e-02, 2.7899e-02, -1.2674e-02, 2.2407e-03),
    5: (0.0, -1.0717e-02, 5.6607e-03, 4.409e-02, -9.8412e-02, 8.6742e-02, -3.6635e-02, 6.081e-03),
    6: (0.0, 1.6185e-03, -1.2975e-02, 4.7436e-02, -9.0525e-02, 8.3344e-02, -3.6937e-02, 6.3025e-03),
    7: (-87.036, 3.0843e-02, -5.6334e-02, 6.5753e-02, -2.8475e-02, 2.9592e-03, 1.1002e-03, 0.0),
    8: (51.546, -1.8563e-02, 1.4305e-01, -1.7583e-01, 1.5877e-01, -8.3234e-02, 1.821e-02, 0.0),
    9: (-64.604, 8.2595e-04, 1.952e-01, -1.7938e-01, 8.2301e-02, 2.4428e-02, -2.2518e-02, 0.0),
    10: (6.3636, -2.0423e-01, 3.747e-01, -3.4441e-01, 2.2381e-01, -6.6216e-02, 7.5239e-03, 0.0),
    11: (2.995, -1.8649e-01, 2.8481e-01, -3.1711e-01, 2.5082e-01, -1.2953e-01, 3.2778e-02, 0.0),
    13: (88.856, -1.7266e-01, 1.19e-01, -3.6844e-01, 4.6249e-01, -4.3695e-01, 2.6378e-01, -6.7874e-02),
    14: (26.511, -4.0466e-01, 4.6193e-01, -6.2677e-01, 6.4046e-01, -4.6001e-01, 2.0885e-01, -4.1537e-02),
    15: (-60.205, -3.2397e-01, 5.0817e-01, -3.8978e-01, 1.7699e-01, -4.8063e-02, 7.5416e-03, -7.0872e-04),
    16: (65.25, -9.2253e-02, 2.0392e-01, -1.6552e-01, 7.6554e-02, -2.1161e-02, 3.2699e-03, -2.6578e-04),
    17: (-83.367, -6.792e-02, 5.2704e-03, -1.4103e-03, 1.2012e-02, -7.0962e-03, 1.548e-03, -1.6284e-04),
    18: (-34.673, -3.6736e-02, -3.2509e-02, 4.3274e-02, -2.6005e-02, 9.651e-03, -2.062e-03, 1.8301e-04),
    19: (0.52067, 5.7564e-04, -2.8274e-02, 1.9973e-02, -3.4729e-03, -8.9512e-04, 4.0427e-04, -4.0421e-05),
    20: (-1.0891, -1.8933e-02, -1.3874e-02, 6.8649e-03, -9.7404e-04, -7.0889e-05, 2.8729e-05, -1.8518e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340430B2/embodiment-11")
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
